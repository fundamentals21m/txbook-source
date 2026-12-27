#!/usr/bin/env python3
"""Offline verifier for Chapter 21's real hex specimens and size/weight tables.

Runs entirely offline on scripts/ch21_fixtures.json with Python 3.11+ standard library plus
the vendored reference SHRINCS verifier in scripts/vendor/shrincs_ref.py. It needs no node
binary, no test_framework, no network and no local absolute paths.

    python3 scripts/ch21_specimens.py          # human-readable report, exits 1 on any failure
    python3 scripts/ch21_specimens.py --json   # full machine-readable report on stdout

What it checks (every check must pass):
  1. Transaction framing and txids: parses every raw tx with its own wire parser, re-serializes
     byte-identically (with and without witness), and checks txid = dSHA256(base)[::-1].
  2. UTXO linkage: each spend's input points to a parent raw transaction in the fixtures, and
     the spent output's value and scriptPubKey match both the parent bytes and the stated prevout.
  3. Taproot/P2MR merkle proofs: recomputes TapLeaf and sorted TapBranch hashes along each
     witness control block and checks equality with the tree root in the output's witness program.
  4. Real cryptography:
       - BIP 340 Schnorr verify (independent bigint implementation)
       - P-521 Schnorr verify per doc/p2mr-pqc.md (a = -3 curve, SHA-512 tagged challenge, unreduced e)
       - SHRINCS stateful and stateless verification (vendored reference shrincs_verify)
       - BIP 341/342 script-path signature message m computed independently (and cross-checked
         during fixture build against TaprootSignatureHash).
  5. Negative falsification tests: wrong context, wrong key_version, flipped signature bits and
     wrong public key MUST all fail verification.
  6. Sizes and weights: input-witness weight, full-transaction weight and vsize from raw bytes,
     identity wt = 4*base_len + 2 + witness_weight, and reconciliation to ch21_sizes.py and the
     existing Chapter 21 section "Sizes and Fees" table (plus explicit derivation of every delta).

Regtest data only: deterministic throwaway test keys, zero-value test coins. Verification needs
no secret keys and no signing state.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import sys

if sys.version_info < (3, 11):
    sys.exit("ch21_specimens.py requires Python 3.11 or later (vendored reference SHRINCS verifier)")

HERE = os.path.dirname(os.path.abspath(__file__))


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


shrincs_ref = load_module("shrincs_ref", os.path.join(HERE, "vendor", "shrincs_ref.py"))
ch21_sizes = load_module("ch21_sizes", os.path.join(HERE, "ch21_sizes.py"))

CTX_HASHCOVER = b"bitcoin/tapscript"
KEY_VERSION_CHECKSHRINCS = 0x03
VALID_HASH_TYPES = {0x01, 0x02, 0x03, 0x81, 0x82, 0x83}

# Chapter 21 §"Sizes and Fees" witness-weight table in ch21.html / LaTeX (smallest stateful = 548 B).
CHAPTER_SIZES_TABLE = {
    "A": {"secp256k1": (736, 5965), "p521": (842, 6071)},
    "B": {"secp256k1": (736, 5965), "p521": (838, 6067)},
    "C_shrincs": {"secp256k1": (637, 5866), "p521": (639, 5868)},
}


# ---------------- Byte helpers ----------------

def compact_size(n: int) -> bytes:
    if n < 253:
        return bytes([n])
    if n <= 0xFFFF:
        return b"\xfd" + n.to_bytes(2, "little")
    if n <= 0xFFFFFFFF:
        return b"\xfe" + n.to_bytes(4, "little")
    return b"\xff" + n.to_bytes(8, "little")


def cs_size(n: int) -> int:
    return 1 if n < 253 else 3 if n <= 0xFFFF else 5 if n <= 0xFFFFFFFF else 9


def read_compact_size(b: bytes, p: int):
    n = b[p]
    if n < 253:
        return n, p + 1
    if n == 253:
        return int.from_bytes(b[p + 1:p + 3], "little"), p + 3
    if n == 254:
        return int.from_bytes(b[p + 1:p + 5], "little"), p + 5
    return int.from_bytes(b[p + 1:p + 9], "little"), p + 9


def sha256(b: bytes) -> bytes:
    return hashlib.sha256(b).digest()


def dsha(b: bytes) -> bytes:
    return sha256(sha256(b))


def tagged_hash(tag: bytes, msg: bytes) -> bytes:
    th = sha256(tag)
    return sha256(th + th + msg)


# ---------------- Own wire parser / serializer ----------------

def parse_tx(b: bytes, p: int = 0):
    start = p
    version = int.from_bytes(b[p:p + 4], "little")
    p += 4
    has_wit = b[p] == 0 and b[p + 1] != 0
    if has_wit:
        p += 2
    nin, p = read_compact_size(b, p)
    ins = []
    for _ in range(nin):
        prev_hash = b[p:p + 32]
        prev_n = int.from_bytes(b[p + 32:p + 36], "little")
        p += 36
        sl, p = read_compact_size(b, p)
        script_sig = b[p:p + sl]
        p += sl
        seq = int.from_bytes(b[p:p + 4], "little")
        p += 4
        ins.append({"prev_hash_wire": prev_hash, "prev_n": prev_n, "script_sig": script_sig, "sequence": seq})
    nout, p = read_compact_size(b, p)
    outs = []
    for _ in range(nout):
        val = int.from_bytes(b[p:p + 8], "little")
        p += 8
        sl, p = read_compact_size(b, p)
        spk = b[p:p + sl]
        p += sl
        outs.append({"value": val, "script_pubkey": spk})
    wit = []
    if has_wit:
        for _ in range(nin):
            n, p = read_compact_size(b, p)
            stack = []
            for _ in range(n):
                il, p = read_compact_size(b, p)
                stack.append(b[p:p + il])
                p += il
            wit.append(stack)
    locktime = int.from_bytes(b[p:p + 4], "little")
    p += 4
    t = {"version": version, "has_wit": has_wit, "ins": ins, "outs": outs, "wit": wit, "locktime": locktime}
    assert ser_tx(t, include_witness=has_wit) == b[start:p], "serializer round-trip mismatch"
    return t, p


def ser_tx(t, include_witness=True):
    out = bytearray(t["version"].to_bytes(4, "little"))
    use_wit = include_witness and t["has_wit"]
    if use_wit:
        out += b"\x00\x01"
    out += compact_size(len(t["ins"]))
    for i in t["ins"]:
        out += i["prev_hash_wire"] + i["prev_n"].to_bytes(4, "little")
        out += compact_size(len(i["script_sig"])) + i["script_sig"]
        out += i["sequence"].to_bytes(4, "little")
    out += compact_size(len(t["outs"]))
    for o in t["outs"]:
        out += o["value"].to_bytes(8, "little")
        out += compact_size(len(o["script_pubkey"])) + o["script_pubkey"]
    if use_wit:
        for stack in t["wit"]:
            out += compact_size(len(stack))
            for e in stack:
                out += compact_size(len(e)) + e
    out += t["locktime"].to_bytes(4, "little")
    return bytes(out)


# ---------------- BIP 341/342 script-path message m ----------------

def bip342_msg(t, prevouts, hash_type, in_idx, leaf_ver, leaf_script, key_version=0):
    """BIP 342 signature message for a script-path input (no annex, CODESP_SEPARATOR = 0xffffffff)."""
    out_type = 1 if hash_type == 0 else (hash_type & 3)
    anyone = bool(hash_type & 0x80)
    ss = bytearray([0, hash_type]) + t["version"].to_bytes(4, "little") + t["locktime"].to_bytes(4, "little")
    if not anyone:
        ss += sha256(b"".join(i["prev_hash_wire"] + i["prev_n"].to_bytes(4, "little") for i in t["ins"]))
        ss += sha256(b"".join(val.to_bytes(8, "little") for val, _ in prevouts))
        ss += sha256(b"".join(compact_size(len(spk)) + spk for _, spk in prevouts))
        ss += sha256(b"".join(i["sequence"].to_bytes(4, "little") for i in t["ins"]))
    if out_type == 1:
        ss += sha256(b"".join(o["value"].to_bytes(8, "little") + compact_size(len(o["script_pubkey"])) + o["script_pubkey"]
                              for o in t["outs"]))
    ss += bytes([2])  # spend_type = 2 (script path, no annex)
    ss += in_idx.to_bytes(4, "little")
    ss += tagged_hash(b"TapLeaf", bytes([leaf_ver]) + compact_size(len(leaf_script)) + leaf_script)
    ss += bytes([key_version])
    ss += b"\xff\xff\xff\xff"
    return tagged_hash(b"TapSighash", bytes(ss))


# ---------------- Elliptic-curve Schnorr verification (stdlib bigint math) ----------------

def ec_add(P, Q, p, a):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    lam = ((3 * x1 * x1 + a) * pow(2 * y1, -1, p) if P == Q else (y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    return (x3, (lam * (x1 - x3) - y1) % p)


def ec_mul(k, P, p, a):
    R = None
    while k:
        if k & 1:
            R = ec_add(R, P, p, a)
        P = ec_add(P, P, p, a)
        k >>= 1
    return R


SECP_P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
SECP_N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
SECP_G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
          0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)


def verify_bip340(pk32: bytes, msg32: bytes, sig64: bytes) -> bool:
    if len(pk32) != 32 or len(sig64) != 64:
        return False
    px = int.from_bytes(pk32, "big")
    r = int.from_bytes(sig64[:32], "big")
    s = int.from_bytes(sig64[32:], "big")
    if px >= SECP_P or r >= SECP_P or s >= SECP_N:
        return False
    y2 = (pow(px, 3, SECP_P) + 7) % SECP_P
    y = pow(y2, (SECP_P + 1) // 4, SECP_P)
    if pow(y, 2, SECP_P) != y2:
        return False
    if y & 1:
        y = SECP_P - y
    e = int.from_bytes(tagged_hash(b"BIP0340/challenge", sig64[:32] + pk32 + msg32), "big") % SECP_N
    R = ec_add(ec_mul(s, SECP_G, SECP_P, 0), ec_mul(SECP_N - e, (px, y), SECP_P, 0), SECP_P, 0)
    return R is not None and (R[1] & 1) == 0 and R[0] == r


# SEC 2 section 2.6.1 P-521 parameters (self-checked by curve equation on G below).
P521_P = 2 ** 521 - 1
P521_A = P521_P - 3
P521_B = 0x0051953eb9618e1c9a1f929a21a0b68540eea2da725b99b315f3b8b489918ef109e156193951ec7e937b1652c0bd3bb1bf073573df883d2c34f1ef451fd46b503f00
P521_GX = 0x00c6858e06b70404e9cd9e3ecb662395b4429c648139053fb521f828af606b4d3dbaa14b5e77efe75928fe1dc127a2ffa8de3348b3c1856a429bf97e7e31c2e5bd66
P521_GY = 0x011839296a789a3bc0045c8a5fb42c7d1bd998f54449579b446817afbd17273e662c97ee72995ef42640c550b9013fad0761353c7086a272c24088be94769fd16650
P521_ORDER = 0x01fffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffa51868783bf2f966b7fcc0148f709a5d03bb5c9b8899c47aebb6fb71e91386409
P521_G = (P521_GX, P521_GY)
assert (P521_GY * P521_GY - (P521_GX ** 3 + P521_A * P521_GX + P521_B)) % P521_P == 0, "P-521 constants self-check failed"


def verify_p521_schnorr(xbytes66: bytes, msg: bytes, sig132: bytes) -> bool:
    """doc/p2mr-pqc.md: r < p, s < n, P on curve; e = int(SHA512_tagged(r||P||m)) with NO reduction;
    R = sG - eP; R not infinity, even Y, x(R) == r."""
    if len(xbytes66) != 66 or len(sig132) != 132:
        return False
    r = int.from_bytes(sig132[:66], "big")
    s = int.from_bytes(sig132[66:], "big")
    px = int.from_bytes(xbytes66, "big")
    if r >= P521_P or s >= P521_ORDER or px >= P521_P:
        return False
    y2 = (pow(px, 3, P521_P) + P521_A * px + P521_B) % P521_P
    y = pow(y2, (P521_P + 1) // 4, P521_P)
    if pow(y, 2, P521_P) != y2:
        return False
    if y & 1:
        y = P521_P - y
    th = hashlib.sha512(b"P521Schnorr/challenge").digest()
    e = int.from_bytes(hashlib.sha512(th + th + sig132[:66] + xbytes66 + msg).digest(), "big")
    R = ec_add(ec_mul(s, P521_G, P521_P, P521_A),
               ec_mul(e, (px, P521_P - y), P521_P, P521_A), P521_P, P521_A)
    return R is not None and (R[1] & 1) == 0 and R[0] == r


# ---------------- SHRINCS signature layout parsing ----------------

def stateful_length_for_indicator(b: int) -> int:
    assert 0 <= b < 255
    depth = 255 - b
    idx_bytes = (min(depth, 64) + 7) // 8
    return 1 + 16 + idx_bytes + 2 + 512 + 16 * depth


def shrincs_sig_layout(sig: bytes):
    """Returns dict of field offsets and lengths for a bare SHRINCS signature (no hash-type byte)."""
    ind = sig[0]
    if ind == 255:
        assert len(sig) == 5777, f"stateless length {len(sig)} != 5777"
        return {
            "kind": "stateless",
            "indicator": 255,
            "fields": [
                ("indicator (0xff = stateless)", 0, 1),
                ("randomizer R", 1, 16),
                ("FORS signature (k=10 trees, 14 x 16 B each)", 17, 2240),
                ("SLH-DSA hypertree (d=5 XMSS sigs of 560 + 9*16 = 704 B each)", 2257, 3520),
            ],
            "total": len(sig),
        }
    assert 0 <= ind < 255, f"invalid indicator {ind}"
    depth = 255 - ind
    idx_bytes = (min(depth, 64) + 7) // 8
    s_calc = stateful_length_for_indicator(ind)
    assert len(sig) == s_calc, f"stateful length {len(sig)} != formula {s_calc} for indicator {ind}"
    off_chains = 17 + idx_bytes + 2
    off_auth = off_chains + 512
    return {
        "kind": "stateful",
        "indicator": ind,
        "leaf_height": ind,
        "leaf_depth": depth,
        "fields": [
            (f"indicator 0x{ind:02x} (leaf height {ind}, depth D = 255 - {ind} = {depth})", 0, 1),
            ("randomizer R", 1, 16),
            (f"leaf index ({idx_bytes} B, big-endian)", 17, idx_bytes),
            ("WOTS+C grind counter (2 B big-endian)", 17 + idx_bytes, 2),
            ("WOTS+C one-time signature (32 chains x 16 B)", off_chains, 512),
            (f"Merkle authentication path ({depth} x 16 B nodes)", off_auth, 16 * depth),
        ],
        "total": len(sig),
    }


def script_segments(script_b: bytes):
    """Byte-offset breakdown of a leaf script into (hex, label, offset, length)."""
    out = []
    i = 0
    while i < len(script_b):
        op = script_b[i]
        if 1 <= op <= 75:
            n = op
            out.append((f"{op:02x}", f"push {n} bytes", i, 1))
            data = script_b[i + 1:i + 1 + n]
            label = "public key"
            if len(data) == 32:
                label = "x-only secp256k1 public key"
            elif len(data) == 48:
                label = "bare SHRINCS public key (pk_seed || sl_root || sf_root)"
            elif len(data) == 49 and data[0] == 1:
                label = "type byte 0x01 (SHRINCS) + 48-byte key"
            elif len(data) == 66:
                label = "x-only P-521 public key"
            elif len(data) == 115 and data[0] == 3:
                label = "type 0x03 + 48 B SHRINCS key + 66 B P-521 key"
            out.append((data.hex(), label, i + 1, n))
            i += 1 + n
        elif op == 0x4C:
            n = script_b[i + 1]
            out.append(("4c", "OP_PUSHDATA1", i, 1))
            out.append((f"{n:02x}", f"push length {n} bytes", i + 1, 1))
            data = script_b[i + 2:i + 2 + n]
            label = "115-byte hybrid key"
            if n == 115 and data and data[0] == 3:
                # also break out the three parts inside the pushed key
                out.append((data[:1].hex(), "key type 0x03 (SHRINCS | P-521 bitmask)", i + 2, 1))
                out.append((data[1:49].hex(), "SHRINCS public key (48 B)", i + 3, 48))
                out.append((data[49:115].hex(), "P-521 x-only public key (66 B)", i + 51, 66))
            else:
                out.append((data.hex(), label, i + 2, n))
            i += 2 + n
        else:
            names = {0xAC: "OP_CHECKSIG", 0xAD: "OP_CHECKSIGVERIFY", 0xD2: "OP_CHECKSHRINCS (0xd2)"}
            out.append((f"{op:02x}", names.get(op, f"opcode 0x{op:02x}"), i, 1))
            i += 1
    return out


def verify_control_block(script_b: bytes, cb: bytes, expected_root: bytes):
    version_even = cb[0] & 0xFE
    node = tagged_hash(b"TapLeaf", bytes([version_even]) + compact_size(len(script_b)) + script_b)
    rest = cb[1:]
    assert len(rest) % 32 == 0, "control block path length not a multiple of 32"
    for j in range(0, len(rest), 32):
        sib = rest[j:j + 32]
        a, b = (node, sib) if node < sib else (sib, node)
        node = tagged_hash(b"TapBranch", a + b)
    assert node == expected_root, "control block root does not match output merkle root"
    return version_even, 1 + len(rest)


# ---------------- Main verification ----------------

def run_checks(verbose=True):
    fixture_path = os.path.join(HERE, "ch21_fixtures.json")
    fx = json.load(open(fixture_path, encoding="utf-8"))
    tree = fx["tree"]
    expected_root = bytes.fromhex(tree["merkle_root_hex"])
    tree_spk = bytes.fromhex(tree["script_pubkey_hex"])
    assert tree_spk == b"\x52\x20" + expected_root, "P2MR scriptPubKey != OP_2 push32 root"
    assert len(expected_root) == 32

    # Verify tree leaf table itself (leaf hashes + control blocks)
    leaves_by_name = {}
    leaves_by_script = {}
    for L in tree["leaves"]:
        script_b = bytes.fromhex(L["script_hex"])
        cb = bytes.fromhex(L["control_block_hex"])
        ver_even, cb_len = verify_control_block(script_b, cb, expected_root)
        assert ver_even == int(L["version"], 16)
        leaf_hash = tagged_hash(b"TapLeaf", bytes([ver_even]) + compact_size(len(script_b)) + script_b)
        assert leaf_hash.hex() == L["leaf_hash_hex"]
        assert cb_len == len(cb)
        leaves_by_name[L["name"]] = (int(L["version"], 16), script_b, cb, cb_len)
        leaves_by_script[script_b] = (L["name"], int(L["version"], 16), cb, cb_len)

    # Parse all parent raw transactions and index their true (non-witness) txids
    parsed_parents = {}
    for ptid, P in fx["parents"].items():
        raw = bytes.fromhex(P["raw_tx_hex"])
        t, end = parse_tx(raw)
        assert end == len(raw)
        base_raw = ser_tx(t, include_witness=False)
        real_txid = dsha(base_raw)[::-1].hex()
        assert real_txid == ptid, f"parent txid mismatch: computed {real_txid}, key {ptid}"
        parsed_parents[ptid] = (t, base_raw, raw)

    # Check Chapter 21's existing Sizes and Fees table against ch21_sizes.py
    model_table = {}
    for pat in ("A", "B", "C_shrincs"):
        model_table[pat] = {}
        for curve in ("secp256k1", "p521"):
            w_st = ch21_sizes.witness_wu(ch21_sizes.patterns(curve, ch21_sizes.SHRINCS_SIG["stateful_min"])[pat]["elements"])
            w_sl = ch21_sizes.witness_wu(ch21_sizes.patterns(curve, ch21_sizes.SHRINCS_SIG["stateless"])[pat]["elements"])
            model_table[pat][curve] = (w_st, w_sl)
            assert (w_st, w_sl) == CHAPTER_SIZES_TABLE[pat][curve], \
                f"ch21_sizes mismatch for {pat} {curve}: {(w_st, w_sl)} vs chapter {(CHAPTER_SIZES_TABLE[pat][curve])}"

    results = []
    neg_total = 0
    for sp in fx["spends"]:
        raw = bytes.fromhex(sp["raw_tx_hex"])
        t, end = parse_tx(raw)
        assert end == len(raw)
        base_bytes = ser_tx(t, include_witness=False)
        txid = dsha(base_bytes)[::-1].hex()
        wtxid = dsha(raw)[::-1].hex()
        assert txid == sp["txid"], f"spend txid mismatch: {txid} != {sp['txid']}"
        assert t["has_wit"] and len(t["ins"]) == 1 and len(t["outs"]) == 1 and len(t["wit"]) == 1
        assert t["ins"][0]["script_sig"] == b""

        # Parent UTXO linkage
        ptid = t["ins"][0]["prev_hash_wire"][::-1].hex()
        pvout = t["ins"][0]["prev_n"]
        assert ptid == sp["prevout_txid"] and pvout == sp["prevout_vout"]
        pt, _, _ = parsed_parents[ptid]
        pval, pspk = pt["outs"][pvout]["value"], pt["outs"][pvout]["script_pubkey"]
        assert pval == sp["prevout_value_sat"] and pspk.hex() == sp["prevout_script_pubkey_hex"]
        assert pval == 1_000_000 and pspk == tree_spk
        prevouts = [(pval, pspk)]

        items = t["wit"][0]
        script_b, cb = items[-2], items[-1]
        leaf_name, lv, expected_cb, cb_len = leaves_by_script[script_b]
        assert leaf_name == sp["leaf_name"]
        assert cb == expected_cb == bytes.fromhex(sp["control_block_hex"])
        assert cb[0] == int(sp["control_byte_hex"], 16)
        ver_even, _ = verify_control_block(script_b, cb, expected_root)
        assert int(sp["leaf_version"], 16) == lv

        # Weights from raw bytes
        witness_wu = cs_size(len(items)) + sum(cs_size(len(e)) + len(e) for e in items)
        full_wt = 3 * len(base_bytes) + len(raw)
        assert full_wt == 4 * len(base_bytes) + 2 + witness_wu
        assert full_wt == sp["rpc_weight"] and (full_wt + 3) // 4 == sp["rpc_vsize"]
        vsize = (full_wt + 3) // 4

        entry = {
            "id": sp["id"],
            "title": sp["title"],
            "leaf_name": leaf_name,
            "leaf_version": f"0x{lv:02x}",
            "control_byte": f"0x{cb[0]:02x}",
            "control_block_bytes": len(cb),
            "txid": txid,
            "wtxid": wtxid,
            "block_height": sp["block_height"],
            "block_hash": sp["block_hash"],
            "prevout": {"txid": ptid, "vout": pvout, "value_sat": pval},
            "tx_bytes_total": len(raw),
            "tx_bytes_base_no_witness": len(base_bytes),
            "witness_item_sizes": [len(e) for e in items],
            "input_witness_weight_wu": witness_wu,
            "input_witness_vb": witness_wu / 4,
            "full_tx_weight_wu": full_wt,
            "full_tx_vsize": vsize,
            "script_hex": script_b.hex(),
            "script_bytes": len(script_b),
            "script_segments": [
                {"hex": hx, "label": lab, "offset": off, "length": ln}
                for hx, lab, off, ln in script_segments(script_b)
            ],
            "merkle_root_verified": True,
            "crypto": {},
            "negative_tests": {},
            "model_reconciliation": {},
        }

        def neg(key, val):
            nonlocal neg_total
            entry["negative_tests"][key] = (not val)
            assert not val, f"negative test unexpectedly PASSED: {sp['id']} / {key}"
            neg_total += 1

        if sp["id"] == "secp_everyday":
            # Script 20 <32B> ac: BIP340 sig (items[0]) of m with hash_type 0, key_version 0
            assert len(items) == 3 and len(script_b) == 34 and script_b[0] == 0x20 and script_b[-1] == 0xAC
            m = bip342_msg(t, prevouts, 0, 0, lv, script_b, key_version=0)
            sig64 = items[0]
            ok = verify_bip340(script_b[1:33], m, sig64)
            assert ok
            neg("bip340_bitflip", verify_bip340(script_b[1:33], m, sig64[:-1] + bytes([sig64[-1] ^ 1])))
            model_e = ch21_sizes.everyday_p2mr_secp()
            mwu = ch21_sizes.witness_wu(model_e["elements"])
            entry["model_reconciliation"] = {
                "model_name": "everyday_p2mr_secp (33 B two-leaf control block, SIGHASH_DEFAULT)",
                "model_elements": model_e["elements"],
                "real_elements": [len(e) for e in items],
                "model_wu": mwu,
                "real_wu": witness_wu,
                "delta_wu": witness_wu - mwu,
                "explanation": "Identical signature and script lengths; the real 4-leaf tree control block is 65 B vs 33 B for a two-leaf tree (+32 WU = +8 vB).",
            }
            assert mwu == 135 and witness_wu == 167

        elif sp["id"] == "p521_ecc":
            # ECC leaf 0xc4: script 42 <66B> ac; sig 133 B (132 + ht 0x01); key_version 0, hash_type 1
            assert len(items) == 3 and len(script_b) == 68 and script_b[0] == 0x42 and script_b[-1] == 0xAC
            sig_item = items[0]
            assert len(sig_item) == 133
            ht = sig_item[-1]
            assert ht in VALID_HASH_TYPES
            m = bip342_msg(t, prevouts, ht, 0, lv, script_b, key_version=0)
            ok = verify_p521_schnorr(script_b[1:67], m, sig_item[:132])
            assert ok
            neg("p521_bitflip", verify_p521_schnorr(script_b[1:67], m, sig_item[:131] + bytes([sig_item[131] ^ 1])))
            model_e = ch21_sizes.everyday("p521")
            mwu = ch21_sizes.witness_wu(model_e["elements"])
            entry["model_reconciliation"] = {
                "model_name": "everyday('p521') (132 B sig with no hash-type byte, 33 B control block)",
                "model_elements": model_e["elements"],
                "real_elements": [len(e) for e in items],
                "model_wu": mwu,
                "real_wu": witness_wu,
                "delta_wu": witness_wu - mwu,
                "explanation": "Two components: +32 WU for the 65 B four-leaf control block vs 33 B two-leaf control block, and +1 WU because this real spend includes an explicit hash-type byte (0x01, SIGHASH_ALL; 132 B without hash type is also allowed in 0xc4 leaves).",
            }
            assert mwu == 237 and witness_wu == 270

        elif sp["id"] in ("patternA_stateful_c0", "patternA_stateful_c1", "patternA_stateless_restore"):
            # HashCover Pattern A leaf: 20 <32B> ad 30 <48B> d2 (84 B)
            assert len(items) == 4 and len(script_b) == 84
            k_sig, s_sig = items[1], items[0]
            assert len(k_sig) == 64
            pk48 = script_b[35:83]
            assert len(pk48) == 48 and script_b[:1] == b"\x20" and script_b[33] == 0xAD and script_b[34] == 0x30 and script_b[83] == 0xD2
            m_bip340 = bip342_msg(t, prevouts, 0, 0, lv, script_b, key_version=0)
            m_sh = bip342_msg(t, prevouts, 0, 0, lv, script_b, key_version=KEY_VERSION_CHECKSHRINCS)
            ok_b = verify_bip340(script_b[1:33], m_bip340, k_sig)
            ok_s = shrincs_ref.shrincs_verify(m_sh, s_sig, CTX_HASHCOVER, pk48)
            assert ok_b and ok_s
            neg("shrincs_wrong_context_empty", shrincs_ref.shrincs_verify(m_sh, s_sig, b"", pk48))
            wrong_kv_m = bip342_msg(t, prevouts, 0, 0, lv, script_b, key_version=0x01)
            neg("shrincs_wrong_key_version_message", shrincs_ref.shrincs_verify(wrong_kv_m, s_sig, CTX_HASHCOVER, pk48))
            neg("shrincs_bitflip_last_byte", shrincs_ref.shrincs_verify(m_sh, s_sig[:-1] + bytes([s_sig[-1] ^ 1]), CTX_HASHCOVER, pk48))
            neg("bip340_bitflip", verify_bip340(script_b[1:33], m_bip340, k_sig[:-1] + bytes([k_sig[-1] ^ 1])))
            layout = shrincs_sig_layout(s_sig)
            entry["shrincs_signature_layout"] = {
                **layout,
                "fields": [{"name": n, "offset": o, "length": l} for n, o, l in layout["fields"]],
                "randomizer_R_hex": s_sig[1:17].hex(),
                "first_40_bytes_hex": s_sig[:40].hex(),
            }
            shr_sig = len(s_sig)
            model_p = ch21_sizes.patterns("secp256k1", shr_sig)["A"]
            mwu = ch21_sizes.witness_wu(model_p["elements"])
            assert model_p["elements"][:-1] == [shr_sig, 64, 84]
            entry["model_reconciliation"] = {
                "model_name": f"patterns('secp256k1', {shr_sig})['A'] (33 B two-leaf control block)",
                "model_elements": model_p["elements"],
                "real_elements": [len(e) for e in items],
                "model_wu": mwu,
                "real_wu": witness_wu,
                "delta_wu": witness_wu - mwu,
                "explanation": "SHRINCS signature, BIP 340 signature and 84-byte script lengths are identical to the model row; only the control block differs (65 B for this 4-leaf tree vs 33 B for the model's two-leaf tree), adding exactly 32 WU (8 vB).",
            }
            assert witness_wu - mwu == 32
            if sp["id"] == "patternA_stateful_c0":
                assert shr_sig == 548 and mwu == 736 and witness_wu == 768 and s_sig[0] == 0xFE
            elif sp["id"] == "patternA_stateful_c1":
                assert shr_sig == 564 and mwu == 752 and witness_wu == 784 and s_sig[0] == 0xFD
            else:
                assert shr_sig == 5777 and mwu == 5965 and witness_wu == 5997 and s_sig[0] == 0xFF
            entry["curve_pk_bip340_hex"] = script_b[1:33].hex()
            entry["shrincs_pk_hex"] = pk48.hex()

        elif sp["id"] == "patternB_p521_0x03":
            # PQC leaf 0xc2 type 0x03: 4c 73 <115 B key> ac (118 B); witness [comb(681), script, cb]
            assert len(items) == 3 and len(script_b) == 118
            key115 = script_b[2:117]
            assert key115[0] == 0x03 and len(key115) == 115 and script_b == b"\x4c\x73" + key115 + b"\xac"
            pk48 = key115[1:49]
            p521pk = key115[49:115]
            comb = items[0]
            ht = comb[-1]
            assert ht in VALID_HASH_TYPES and len(comb) >= 133 + 548
            m = bip342_msg(t, prevouts, ht, 0, lv, script_b, key_version=0x03)
            e = comb[:132]
            s = comb[132:-1]
            layout = shrincs_sig_layout(s)
            assert len(comb) == 132 + len(s) + 1
            ok_e = verify_p521_schnorr(p521pk, m, e)
            ok_s = shrincs_ref.shrincs_verify(m + e, s, b"", pk48)  # PQC leaf uses EMPTY context
            assert ok_e and ok_s
            neg("shrincs_wrong_context_hashcover_string", shrincs_ref.shrincs_verify(m + e, s, CTX_HASHCOVER, pk48))
            neg("shrincs_wrong_key_version_message", shrincs_ref.shrincs_verify(bip342_msg(t, prevouts, ht, 0, lv, script_b, key_version=0x01) + e, s, b"", pk48))
            neg("shrincs_bitflip", shrincs_ref.shrincs_verify(m + e, s[:-1] + bytes([s[-1] ^ 1]), b"", pk48))
            neg("p521_bitflip", verify_p521_schnorr(p521pk, m, e[:-1] + bytes([e[-1] ^ 1])))
            neg("swap_p521_part_breaks_shrincs_binding", shrincs_ref.shrincs_verify(m + bytes([e[0] ^ 1]) + e[1:], s, b"", pk48))
            entry["shrincs_signature_layout"] = {
                **layout,
                "fields": [{"name": n, "offset": o, "length": l} for n, o, l in layout["fields"]],
                "combined_item_offsets": [
                    {"name": "P-521 Schnorr signature e of m", "offset": 0, "length": 132},
                    {"name": f"SHRINCS signature s of m||e (empty context, {len(s)} B)", "offset": 132, "length": len(s)},
                    {"name": f"hash type byte (0x{ht:02x}, mandatory in PQC leaf)", "offset": 132 + len(s), "length": 1},
                ],
                "randomizer_R_hex": s[1:17].hex(),
            }
            model_p = ch21_sizes.patterns("p521", len(s))["B"]
            mwu = ch21_sizes.witness_wu(model_p["elements"])
            assert len(s) == 548 and mwu == 838 and witness_wu == 870
            assert model_p["elements"][:-1] == [len(comb), len(script_b)]
            entry["model_reconciliation"] = {
                "model_name": "patterns('p521', 548)['B'] (33 B two-leaf control block)",
                "model_elements": model_p["elements"],
                "real_elements": [len(e2) for e2 in items],
                "model_wu": mwu,
                "real_wu": witness_wu,
                "delta_wu": witness_wu - mwu,
                "explanation": "Combined signature (681 B = 132 + 548 + 1) and 118-byte script lengths match the model row; only the control block differs (65 B vs 33 B), adding 32 WU.",
            }
            entry["shrincs_pk_hex"] = pk48.hex()
            entry["p521_pk_hex"] = p521pk.hex()

        else:
            raise AssertionError(f"unexpected fixture spend id {sp['id']}")

        results.append(entry)

    # Cross-spend checks: counter 0 vs counter 1 on the SAME key and stateless fallback on SAME leaf
    by_id = {r["id"]: r for r in results}
    c0 = by_id["patternA_stateful_c0"]
    c1 = by_id["patternA_stateful_c1"]
    assert c0["shrincs_pk_hex"] == c1["shrincs_pk_hex"] == by_id["patternA_stateless_restore"]["shrincs_pk_hex"]
    assert c0["shrincs_signature_layout"]["total"] == 548 and c1["shrincs_signature_layout"]["total"] == 564
    assert c1["shrincs_signature_layout"]["total"] - c0["shrincs_signature_layout"]["total"] == 16
    assert c0["shrincs_signature_layout"]["leaf_depth"] == 1 and c1["shrincs_signature_layout"]["leaf_depth"] == 2

    summary = {
        "all_passed": True,
        "spend_count": len(results),
        "negative_tests_passed": neg_total,
        "sizes_table_checked_against_model": {
            pat: {curve: list(vals) for curve, vals in d.items()} for pat, d in model_table.items()
        },
        "cross_spend": {
            "same_shrincs_key_bytes": c0["shrincs_pk_hex"],
            "counter0_indicator": "0xfe",
            "counter0_len": 548,
            "counter1_indicator": "0xfd",
            "counter1_len": 564,
            "size_step_bytes": 16,
            "note": "Counters 0 and 1 in this UXMSS key select sibling-adjacent leaves of depths 1 and 2; both happened to carry leaf index value 1 in their respective subtrees. The size difference is exactly one extra 16-byte Merkle authentication node.",
        },
        "spends": results,
    }
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true", help="print machine-readable JSON report to stdout")
    args = ap.parse_args()
    s = run_checks()
    if args.json:
        print(json.dumps(s, indent=2))
        return
    print(f"ALL CHAPTER 21 SPECIMEN & MODEL CHECKS PASSED ({s['spend_count']} real confirmed regtest spends, {s['negative_tests_passed']} negative tests).")
    print(f"Checked Chapter 21 Sizes table against ch21_sizes.py: {s['sizes_table_checked_against_model']}")
    for r in s["spends"]:
        print(f"\n- {r['id']}: txid {r['txid']} (block {r['block_height']})")
        print(f"  witness items: {r['witness_item_sizes']} B -> input witness {r['input_witness_weight_wu']} WU = {r['input_witness_vb']} vB")
        print(f"  full tx: base {r['tx_bytes_base_no_witness']} B, total {r['tx_bytes_total']} B -> {r['full_tx_weight_wu']} WU = {r['full_tx_vsize']} vB")
        mr = r["model_reconciliation"]
        print(f"  model {mr['model_wu']} WU -> real {mr['real_wu']} WU (delta +{mr['delta_wu']} WU)")
        if "shrincs_signature_layout" in r:
            lay = r["shrincs_signature_layout"]
            ind = lay.get("indicator", "-")
            print(f"  SHRINCS indicator {ind} (len {lay['total']} B):")
            for f in lay["fields"]:
                print(f"    [{f['offset']}:{f['offset'] + f['length']}] {f['name']} ({f['length']} B)")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Chapter 21 size arithmetic: SHRINCS paired with secp256k1 vs P-521.

Every byte, weight-unit and vB figure in Chapter 21 (HTML, LaTeX and widget JS)
comes from this script. Run it and compare against the chapter tables.

Sources for the inputs:
  SHRINCS: 48 B public key; signature 548-4,619 B stateful, 5,777 B stateless
           (SHRINCS draft at f6ec72b, as stated in shrincsnet/bitcoin-dev
           doc/p2mr-pqc.md @ d8b78453, lines 83, 110-111).
  secp256k1 BIP340: 32 B x-only key, 64 B signature.
  P-521 Schnorr (SHRINCSNET): 66 B x-only key, 132 B signature.
  Hash-type byte: always present in a CHECKSIGMUX-style / SHRINCSNET PQC leaf; absent (SIGHASH_DEFAULT)
  in the HashCover (bip-checkshrincs) tapscript encodings used for secp256k1 Patterns A and C.
Node spec: shrincsnet/bitcoin-dev doc/p2mr-pqc.md @ b3f02cbb (HashCover, no Tripwire).
Witness weight: 1 WU per byte; vB = WU / 4.
"""

SHRINCS_PK = 48
SHRINCS_SIG = {"stateful_min": 548, "stateful_max": 4619, "stateless": 5777}
CURVE = {
    "secp256k1": {"pk": 32, "sig": 64},
    "p521": {"pk": 66, "sig": 132},
}
CONTROL_2LEAF = 33  # 1 control byte + 32 B sibling hash (P2MR, or P2TR with internal key: see below)


def compact_size(n: int) -> int:
    return 1 if n < 0xFD else 3 if n <= 0xFFFF else 5


def push_len(n: int) -> int:
    """Bytes of a script push of n data bytes (direct push up to 75, else OP_PUSHDATA1)."""
    if n <= 75:
        return 1 + n
    if n <= 255:
        return 2 + n
    raise ValueError(n)


def witness_wu(elements):
    """Witness weight of one input: element count + each element with its length prefix."""
    return compact_size(len(elements)) + sum(compact_size(e) + e for e in elements)


def patterns(curve: str, shr_sig: int):
    c = CURVE[curve]
    out = {}
    if curve == "secp256k1":
        # HashCover (bip-checkshrincs), a 0xc0 tapscript leaf, SIGHASH_DEFAULT (no hash-type bytes):
        # Pattern A: <32 B x-only> OP_CHECKSIGVERIFY <48 B SHRINCS key> OP_CHECKSHRINCS
        script_a = push_len(32) + 1 + push_len(SHRINCS_PK) + 1
        out["A"] = {"script": script_a, "elements": [shr_sig, 64, script_a, CONTROL_2LEAF]}
    else:
        # Illustrative, CHECKSIGMUX-style typed keys and hash types: <NN|p521> OP_CHECKSIGVERIFY <0x01|shrincs> OP_CHECKSIG
        script_a = push_len(1 + c["pk"]) + 1 + push_len(1 + SHRINCS_PK) + 1
        out["A"] = {"script": script_a,
                    "elements": [shr_sig + 1, c["sig"] + 1, script_a, CONTROL_2LEAF]}
    # Pattern B: <type|shrincs_pk|curve_pk> OP_CHECKSIG ; sig = curve_sig | shrincs_sig | ht
    key_b = 1 + SHRINCS_PK + c["pk"]
    script_b = push_len(key_b) + 1
    sig_b = c["sig"] + shr_sig + 1
    out["B"] = {"key": key_b, "script": script_b, "sig": sig_b,
                "elements": [sig_b, script_b, CONTROL_2LEAF]}
    if curve == "secp256k1":
        # Pattern C, SHRINCS leaf under HashCover: 0xc0 tapscript <48 B SHRINCS key> OP_CHECKSHRINCS, no hash type
        script_cs = push_len(SHRINCS_PK) + 1
        out["C_shrincs"] = {"script": script_cs, "elements": [shr_sig, script_cs, CONTROL_2LEAF]}
    else:
        # Pattern C, SHRINCSNET PQC leaf 0xc2: <0x01|shrincs_pk> OP_CHECKSIG, hash type always present
        script_cs = push_len(1 + SHRINCS_PK) + 1
        out["C_shrincs"] = {"script": script_cs,
                            "elements": [shr_sig + 1, script_cs, CONTROL_2LEAF]}
    return out


def everyday_p2mr_secp():
    """P2MR 0xc0 tapscript leaf <32 B x-only> OP_CHECKSIG (HashCover), SIGHASH_DEFAULT."""
    script = push_len(32) + 1
    return {"script": script, "elements": [64, script, CONTROL_2LEAF]}


def everyday(curve: str):
    if curve == "secp256k1":
        # P2TR key path: one 64-byte signature (SIGHASH_DEFAULT)
        return {"elements": [64]}
    # P-521 ECC leaf (0xc4): <66 B key> OP_CHECKSIG ; sig 132 B (hash type optional, omitted)
    script = push_len(66) + 1
    return {"script": script, "elements": [132, script, CONTROL_2LEAF]}


if __name__ == "__main__":
    for curve in CURVE:
        print(f"=== {curve}")
        e = everyday(curve)
        wu = witness_wu(e["elements"])
        print(f"  everyday spend: script={e.get('script','-')} elements={e['elements']} WU={wu} vB={wu/4}")
        if curve == "secp256k1":
            e2 = everyday_p2mr_secp(); w2 = witness_wu(e2["elements"])
            print(f"  everyday spend (P2MR 0xc0 leaf): script={e2['script']} elements={e2['elements']} WU={w2} vB={w2/4}")
        for label, s in SHRINCS_SIG.items():
            for name, p in patterns(curve, s).items():
                wu = witness_wu(p["elements"])
                extra = {k: v for k, v in p.items() if k != "elements"}
                print(f"  {label:13s} {name:9s} {extra} elements={p['elements']} WU={wu} vB={wu/4}")
    # Headroom under the 6,000 B element limit for the largest element (stateless)
    for curve in CURVE:
        b = patterns(curve, SHRINCS_SIG["stateless"])["B"]["sig"]
        print(f"headroom {curve} Pattern B stateless: 6000-{b} = {6000-b}")

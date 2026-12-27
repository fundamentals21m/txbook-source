#!/usr/bin/env python3
"""Regenerate scripts/ch21_fixtures.json from a fresh local regtest node (provenance tool).

Chapter 21's public specimen data is verified offline by scripts/ch21_specimens.py with NO
node binary, NO network access and NO local paths. This script is only needed to regenerate
the fixtures from scratch on a machine that has built shrincsnet/bitcoin-dev with HashCover.

Run (Python 3.11+):
    python3 scripts/build_ch21_fixtures.py \
        --repo /path/to/bitcoin-dev \
        --out scripts/ch21_fixtures.json

It starts a throwaway regtest bitcoind on a fresh temporary datadir (ports 18743/18744 by
default), creates fixed-seed throwaway test keys (no real funds, regtest coins only), funds
six P2MR outputs, spends them through six leaves (every spend passed to testmempoolaccept and
confirmed in a block), records raw transactions via RPC and shuts the node down cleanly.

It intentionally invokes NO git commands; the node commit is recorded from --node-commit
(default: the b3f02cbb commit this fixture set was generated against, verified by assertions
on the tree address and root).
"""
import argparse
import base64
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

if sys.version_info < (3, 11):
    sys.exit("build_ch21_fixtures.py needs Python 3.11 or later")

SHRINCS_TAPSCRIPT_CTX = b"bitcoin/tapscript"
SHRINCS_TAPSCRIPT_KEY_VERSION = 0x03
AMOUNT = 1_000_000  # sats per P2MR funding output (0.01 BTC regtest)
FEE = 20_000        # sats per spend

EXPECTED_SPK_HEX = "5220afc21af0b2ece61ab815f42788fe00035d12d107c392759bcbc0db94d42dd1fa"
EXPECTED_ADDRESS = "bcrt1z4lpp4u9jannp4wq47snc3lsqqdw395g8cwf8tx7tcrdef4pd68aql3ltd3"
EXPECTED_ROOT = "afc21af0b2ece61ab815f42788fe00035d12d107c392759bcbc0db94d42dd1fa"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="/Users/brianhirschfield/Claude/research/shrincs-migration/bitcoin-dev",
                    help="built shrincsnet/bitcoin-dev checkout (build/bin/bitcoind and test/functional)")
    ap.add_argument("--node-commit", default="b3f02cbb89d73cabfd69ca3e81c2c145d735eb79")
    ap.add_argument("--rpcport", type=int, default=18743)
    ap.add_argument("--p2pport", type=int, default=18744)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "ch21_fixtures.json"))
    args = ap.parse_args()

    bindir = os.path.join(args.repo, "build", "bin")
    for b in ("bitcoind",):
        if not os.path.isfile(os.path.join(bindir, b)):
            sys.exit(f"{os.path.join(bindir, b)} not found")
    sys.path.insert(0, os.path.join(args.repo, "test", "functional"))

    from test_framework.crypto import p521, shrincs
    from test_framework import p2mr
    from test_framework.script import (CScript, OP_CHECKSIG, OP_CHECKSIGVERIFY, OP_CHECKSHRINCS,
                                       LEAF_VERSION_TAPSCRIPT, SIGHASH_ALL)
    from test_framework.messages import COutPoint, CTransaction, CTxIn, CTxInWitness, CTxOut

    tmp = tempfile.mkdtemp(prefix="ch21-regtest-", dir=os.environ.get("TMPDIR"))
    datadir = os.path.join(tmp, "node")
    os.makedirs(datadir)
    pidfile = os.path.join(tmp, "bitcoind.pid")
    rpcuser, rpcpass = "ch21fixture", "ch21fixturepw"

    def rpc_nowallet(method, *params):
        body = json.dumps({"jsonrpc": "2.0", "id": "ch21", "method": method, "params": list(params)}).encode()
        req = urllib.request.Request(
            f"http://127.0.0.1:{args.rpcport}/", data=body,
            headers={"Content-Type": "application/json",
                     "Authorization": "Basic " + base64.b64encode(f"{rpcuser}:{rpcpass}".encode()).decode()},
            method="POST")
        with urllib.request.urlopen(req, timeout=120) as r:
            res = json.loads(r.read())
        if res.get("error"):
            raise RuntimeError(f"RPC {method} error: {res['error']}")
        return res["result"]

    proc = subprocess.Popen([
        os.path.join(bindir, "bitcoind"), "-regtest", f"-datadir={datadir}", "-daemon=0",
        f"-rpcport={args.rpcport}", f"-port={args.p2pport}", "-listen=0", "-fallbackfee=0.0002",
        f"-rpcuser={rpcuser}", f"-rpcpassword={rpcpass}", "-rpcbind=127.0.0.1", "-rpcallowip=127.0.0.1",
        f"-pid={pidfile}", "-testactivationheight=p2mr@1", "-testactivationheight=hashcover@1",
    ], stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

    try:
        deadline = time.time() + 90
        while True:
            try:
                rpc_nowallet("getblockchaininfo")
                break
            except Exception:
                if time.time() > deadline:
                    raise RuntimeError("bitcoind did not become ready within 90s")
                time.sleep(0.5)
        rpc_nowallet("createwallet", "demo")

        def mine(n=1):
            mine_addr = rpc_nowallet("getnewaddress", "", "bech32")
            return rpc_nowallet("generatetoaddress", n, mine_addr)

        print("Generating fixed-seed test keys (pure-Python SHRINCS keygen)...", flush=True)
        t_keygen = time.time()
        secp_sk, secp_pk = p2mr.generate_secp256k1_key(b"migration demo secp256k1")
        p521_sk, p521_pk = p521.generate_key(b"migration demo p521")
        sh = p2mr.ShrincsKey(b"migration demo shrincs (tapscript)", depth=8)   # unbalanced tree
        sh3 = p2mr.ShrincsKey(b"migration demo shrincs (0x03)", depth=8)
        print(f"Keys generated in {time.time() - t_keygen:.1f}s", flush=True)

        T, E, Q = LEAF_VERSION_TAPSCRIPT, p2mr.LEAF_VERSION_ECC, p2mr.LEAF_VERSION_PQC
        leaves_spec = [
            ("secp256k1", CScript([secp_pk, OP_CHECKSIG]), T),
            ("p521", CScript([p521_pk, OP_CHECKSIG]), E),
            ("secp256k1+SHRINCS", CScript([secp_pk, OP_CHECKSIGVERIFY, sh.pubkey, OP_CHECKSHRINCS]), T),
            ("p521+SHRINCS", CScript([p2mr.pqc_hybrid_pubkey(sh3, p521_pk), OP_CHECKSIG]), Q),
        ]
        tree = p2mr.p2mr_construct(leaves_spec)
        spk_hex = bytes(tree.scriptPubKey).hex()
        assert spk_hex == EXPECTED_SPK_HEX, f"tree scriptPubKey changed: {spk_hex}"
        assert tree.merkle_root.hex() == EXPECTED_ROOT, f"tree root changed: {tree.merkle_root.hex()}"

        mine(101)
        p2mr_addr = rpc_nowallet("decodescript", spk_hex)["address"]
        assert p2mr_addr == EXPECTED_ADDRESS, f"address changed: {p2mr_addr}"

        # Six independent P2MR funding outputs of 1,000,000 sats each, all mined in one block.
        fund_txids = [rpc_nowallet("sendtoaddress", p2mr_addr, f"{AMOUNT / 1e8:.8f}") for _ in range(6)]
        mine(1)
        fb_hash = rpc_nowallet("getbestblockhash")
        fb_info = rpc_nowallet("getblock", fb_hash, 1)
        fb_height = fb_info["height"]
        for ft in fund_txids:
            assert ft in fb_info["tx"], f"funding tx {ft} not in mined block {fb_hash}"
        fund_raws = {ft: rpc_nowallet("getrawtransaction", ft, False, fb_hash) for ft in fund_txids}
        spent_outpoints = []
        for ft in fund_txids:
            dec = rpc_nowallet("decoderawtransaction", fund_raws[ft])
            matches = [v for v in dec["vout"] if v["value"] == AMOUNT / 1e8 and v["scriptPubKey"]["hex"] == spk_hex]
            assert len(matches) == 1, f"expected 1 P2MR output in funding tx {ft}, got {len(matches)}"
            spent_outpoints.append((ft, matches[0]["n"]))

        print(f"Funded 6 P2MR outputs (1,000,000 sats each) in block {fb_height} ({fb_hash})", flush=True)

        back_spk = bytes.fromhex(rpc_nowallet("getaddressinfo", rpc_nowallet("getnewaddress", "", "bech32"))["scriptPubKey"])

        def sighash(tx, leaf, key_version=0, hash_type=0):
            spent = CTxOut(AMOUNT, tree.scriptPubKey)
            return p2mr.p2mr_sighash(tx, [spent], hash_type, 0, leaf, key_version=key_version)

        def sign_for(key, mode):
            def runner(tx, leaf):
                if mode == "secp":
                    items = [(p2mr.sign_secp256k1(secp_sk, sighash(tx, leaf)), "BIP 340 signature")]
                elif mode == "p521":
                    items = [(p2mr.sign_ecc(p521_sk, sighash(tx, leaf, 0, SIGHASH_ALL), SIGHASH_ALL),
                              "P-521 signature + hash type")]
                elif mode.startswith("secp_shr"):
                    counter = None if mode == "secp_shr_stateless" else int(mode.rsplit("_", 1)[1])
                    k = p2mr.sign_secp256k1(secp_sk, sighash(tx, leaf))
                    s = shrincs.shrincs_sign(sighash(tx, leaf, SHRINCS_TAPSCRIPT_KEY_VERSION),
                                             SHRINCS_TAPSCRIPT_CTX, key.seckey, counter, None)
                    label = "SHRINCS stateless" if counter is None else f"SHRINCS stateful, counter {counter}"
                    items = [(s, label), (k, "BIP 340 signature")]
                elif mode == "p521_hybrid":
                    s = p2mr.sign_pqc_hybrid(sh3, p521_sk, sighash(tx, leaf, p2mr.KEY_TYPE_HYBRID, SIGHASH_ALL), SIGHASH_ALL)
                    items = [(s, "combined signature (type 0x03)")]
                else:
                    raise ValueError(mode)
                return items, [{"part": lbl, "size": len(b)} for b, lbl in items]
            return runner

        plan = [
            ("secp_everyday", "secp256k1", "secp", "Everyday secp256k1 spend (0xc0 tapscript leaf)"),
            ("p521_ecc", "p521", "p521", "P-521 ECC leaf spend (0xc4)"),
            ("patternA_stateful_c0", "secp256k1+SHRINCS", "secp_shr_0", "Pattern A: stateful counter 0 (548 B SHRINCS)"),
            ("patternA_stateful_c1", "secp256k1+SHRINCS", "secp_shr_1", "Pattern A: stateful counter 1 (564 B SHRINCS)"),
            ("patternB_p521_0x03", "p521+SHRINCS", "p521_hybrid", "Pattern B: SHRINCSNET key type 0x03 (P-521 + SHRINCS)"),
            ("patternA_stateless_restore", "secp256k1+SHRINCS", "secp_shr_stateless", "Pattern A after restore: stateless (5,777 B SHRINCS)"),
        ]

        leaves_map = tree.leaves
        submitted = []
        for i, (sid, lname, mode, title) in enumerate(plan):
            leaf = leaves_map[lname]
            ft, vn = spent_outpoints[i]
            tx = CTransaction()
            tx.version = 2
            tx.vin = [CTxIn(COutPoint(int(ft, 16), vn), nSequence=0xfffffffd)]
            tx.vout = [CTxOut(AMOUNT - FEE, back_spk)]
            t0 = time.time()
            items, parts = sign_for(sh if lname == "secp256k1+SHRINCS" else sh3, mode)(tx, leaf)
            secs = time.time() - t0
            cb = p2mr.p2mr_control_block(leaf)
            tx.wit.vtxinwit = [CTxInWitness()]
            tx.wit.vtxinwit[0].scriptWitness.stack = [it[0] for it in items] + [bytes(leaf.script), cb]
            raw_hex = tx.serialize().hex()
            raw_base_hex = tx.serialize_without_witness().hex()
            our_txid = hashlib.sha256(hashlib.sha256(bytes.fromhex(raw_base_hex)).digest()).digest()[::-1].hex()
            tma = rpc_nowallet("testmempoolaccept", [raw_hex])[0]
            if not tma["allowed"]:
                sys.exit(f"{sid} refused by testmempoolaccept: {tma}")
            txid = rpc_nowallet("sendrawtransaction", raw_hex)
            assert txid == our_txid, f"RPC txid {txid} != computed {our_txid}"
            submitted.append((sid, title, lname, leaf, txid, raw_hex, tx, parts, round(secs, 2), tma))
            print(f"  accepted & broadcast {sid}: {txid} (signed in {secs:.2f}s)", flush=True)

        spend_block_hash = mine(1)[-1]
        sb_info = rpc_nowallet("getblock", spend_block_hash, 1)
        sb_height = sb_info["height"]
        spends_out = []
        for sid, title, lname, leaf, txid, raw_hex, tx, parts, secs, tma in submitted:
            assert txid in sb_info["tx"], f"spend {txid} not in mined block"
            assert rpc_nowallet("getrawtransaction", txid, False, spend_block_hash) == raw_hex, \
                f"RPC raw tx mismatch for mined spend {txid}"
            ft, vn = tx.vin[0].prevout.hash.to_bytes(32, "little")[::-1].hex(), tx.vin[0].prevout.n
            assert rpc_nowallet("gettxout", ft, vn) is None, f"prevout {ft}:{vn} still unspent after mining"
            cb = bytes(p2mr.p2mr_control_block(leaf))
            dec = rpc_nowallet("decoderawtransaction", raw_hex)
            spends_out.append({
                "id": sid,
                "title": title,
                "leaf_name": lname,
                "leaf_version": f"0x{leaf.version:02x}",
                "txid": txid,
                "raw_tx_hex": raw_hex,
                "block_height": sb_height,
                "block_hash": spend_block_hash,
                "rpc_vsize": dec["vsize"],
                "rpc_weight": dec["weight"],
                "prevout_txid": ft,
                "prevout_vout": vn,
                "prevout_value_sat": AMOUNT,
                "prevout_script_pubkey_hex": spk_hex,
                "mempool_accept_allowed": tma["allowed"],
                "sign_seconds_on_author_machine": secs,
                "sig_part_labels_from_signer": parts,
                "control_byte_hex": cb[:1].hex(),
                "control_block_hex": cb.hex(),
            })

        fixture = {
            "format_version": 1,
            "description": "Real confirmed regtest transactions for txbook Chapter 21 (P2MR + SHRINCS + secp256k1 / P-521). Public test data only; deterministic throwaway test keys, regtest coins of zero value. Private keys and SHRINCS signing state are NOT included and are not needed to verify anything.",
            "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "node": {
                "repo": "shrincsnet/bitcoin-dev",
                "commit": args.node_commit,
                "testactivationheight": {"p2mr": 1, "hashcover": 1},
                "shrincs_reference_impl_commit": "4a01ad55578d83931ffa4b29f6a8931691725a12",
            },
            "tree": {
                "network": "regtest",
                "address": p2mr_addr,
                "script_pubkey_hex": spk_hex,
                "merkle_root_hex": EXPECTED_ROOT,
                "leaves": [
                    {
                        "name": name,
                        "version": f"0x{leaves_map[name].version:02x}",
                        "script_hex": bytes(leaves_map[name].script).hex(),
                        "leaf_hash_hex": leaves_map[name].leaf_hash.hex(),
                        "control_block_hex": bytes(p2mr.p2mr_control_block(leaves_map[name])).hex(),
                    }
                    for name, _, _ in leaves_spec
                ],
            },
            "parents": {
                ft: {
                    "raw_tx_hex": fund_raws[ft],
                    "block_height": fb_height,
                    "block_hash": fb_hash,
                }
                for ft in fund_txids
            },
            "spends": spends_out,
        }
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(fixture, f, indent=2, sort_keys=False)
            f.write("\n")
        print(f"Wrote {args.out} ({os.path.getsize(args.out)} bytes)", flush=True)
    finally:
        try:
            rpc_nowallet("stop")
        except Exception:
            pass
        try:
            proc.wait(timeout=60)
        except Exception:
            proc.terminate()
            try:
                proc.wait(timeout=15)
            except Exception:
                proc.kill()
        shutil.rmtree(tmp, ignore_errors=True)
        print("Temporary regtest node stopped and temp datadir removed.", flush=True)


if __name__ == "__main__":
    main()

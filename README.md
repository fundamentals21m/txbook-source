# Bitcoin Transactions: LaTeX source, PDF and scripts (`txbook-source`)

This is the LaTeX source and PDF edition of **Bitcoin Transactions: Every Byte Tells a Story** (Imagined by Brian Hirschfield).

- **Live HTML web edition repository:** [`fundamentals21m/txbook`](https://github.com/fundamentals21m/txbook), deployed to `https://txbook.magicinternetmath.com`.
- **Authoritative LaTeX:** `bitcoin-transactions.tex` (contains all 21 chapters and appendices). Build with `/usr/local/texlive/2024/bin/universal-darwin/pdflatex -interaction=nonstopmode -halt-on-error bitcoin-transactions.tex` (run three passes).
- **`web/` directory warning:** `web/` is an older, **stale** HTML mirror that stops at `ch20.html`. It is **not** the deployed website. For live HTML chapters edit root files in `fundamentals21m/txbook` (`ch21.html`, etc.), never `web/` here.

## Chapter 21 development (SHRINCS with secp256k1 and P-521)

Chapter 21 is being developed openly here with scoped GitHub Issues and pull requests.

- **Development specification and task map:** [`docs/ch21-development.md`](docs/ch21-development.md)
- **Task board:** the GitHub Issues of this repository (label `ch21`). Chapter 21 edits must land in **both** `bitcoin-transactions.tex` (here) and `ch21.html` (in `fundamentals21m/txbook`) — see the development doc for the section-number and anchor map.

### Verify Chapter 21's real specimens offline

No Bitcoin node, no network access and no local absolute paths are needed. Requires **Python 3.11+** (standard library only, plus the vendored reference verifier in `scripts/vendor/shrincs_ref.py`):

```bash
python3 scripts/ch21_specimens.py          # human-readable report; exits non-zero on any failure
python3 scripts/ch21_specimens.py --json   # machine-readable offsets, hex, weights and checks
```

This verifies the real confirmed regtest transactions in `scripts/ch21_fixtures.json` (transaction round-trip, true non-witness `txid` derivation, UTXO linkage to parent raw transactions, TapLeaf/TapBranch control-block merkle proofs, BIP 340 and P-521 Schnorr signatures, SHRINCS stateful and stateless signatures via the reference `shrincs_verify`), runs negative falsification tests, and checks every number against `scripts/ch21_sizes.py` and the existing chapter size table.

To regenerate fixtures from a fresh local regtest node (requires a built `shrincsnet/bitcoin-dev` with HashCover), see `scripts/build_ch21_fixtures.py --help`. The fixtures contain public keys, scripts, witnesses and raw transactions only — never private keys or SHRINCS signing state.

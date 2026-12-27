# Chapter 21 development specification — SHRINCS with secp256k1 and P-521

Status: active specification for public development via pull requests (created 2026-12-27).
Chapter 21 of *Bitcoin Transactions: Every Byte Tells a Story* is `ch21.html` (repo `fundamentals21m/txbook`) and the Chapter 21 block of `bitcoin-transactions.tex` (this repo, starting near line 12938). A standalone copy `scripts/ch21_chapter.tex` also exists in this repo; if you change Chapter 21 LaTeX, update `scripts/ch21_chapter.tex` to match or ask in the issue whether it should be kept synced. Keep chapter title `SHRINCS with secp256k1 and P-521` unchanged so existing navigation and the X card `images/og/ch21.png` stay accurate.

## 1. How dual-format PRs work here

- **Live HTML:** root `ch21.html` in `https://github.com/fundamentals21m/txbook`. Deployed at `https://txbook.magicinternetmath.com/ch21.html`.
- **LaTeX + PDF + size scripts:** this repository (`fundamentals21m/txbook-source`).
- **Never edit `web/` in this repository.** It is a stale mirror ending at `web/ch20.html` and is not deployed.
- **Dual-format rule (skill `study-guide-dual-format`):** substantive content changes land in both HTML and LaTeX in the same logical change set. HTML-only interactive widgets, CSS and JS do not need LaTeX equivalents; every heading (`<h2>`/`<h3>` ↔ `\section{}`/`\subsection{}`), factual claim, table, script specimen and cross-reference must match in facts across both.
- **Chapter 21 structure gotcha:** the skill's `parity_scan.py` uses a hard-coded chapter list ending at `ch20` and silently skips `ch21`. Compare Chapter 21 headings directly (HTML `<h2>`/`<h3>` normalized against LaTeX `\section`/`\subsection` under the Chapter 21 `\chapter`, ignoring widget markup). Use `grep -E '^\\chapter(\[|\{)'` if counting chapters.
- **Scope discipline:** an issue covers only the files and sections it names. Do not reformat or "improve" other chapters. Never reintroduce the SHRINCSNET Tripwire (removed in PR #118; node commit `b3f02cbb` below).

## 2. Pinned primary sources (all URLs checked HTTP 200 on 2026-12-27)

| Source | Pin | URL / locator |
|---|---|---|
| SHRINCS draft BIP `SHRINCS.md`, v0.2.0 (pin currently cited in ch21 footnote) | `4a01ad55578d83931ffa4b29f6a8931691725a12` | https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/SHRINCS.md |
| SHRINCS BIP submission (`bip-XXXX.md` in `SHRINCS/bips`; `bip-XXXX.md` line numbers match `SHRINCS.md` at `4a01ad5` 1:1; active `shrincs.review` R4 pin `PIN-R4-bip`) | `7bfbd444c4dd8b3899413509b4c0fec5a5c3a1de` | `SHRINCS/bips` at `7bfbd444…`, `bip-XXXX.md` and `bip-XXXX/impl/shrincs.py` |
| Updated `SHRINCS.md` (`shrincs.review` R4 pin `PIN-R4-bip-src`; two-line diff vs `4a01ad5`, including L2992 counter-persistence tightening) | `aba7b302fbd97059a52f06c3feb2acde9d3f56e0` | `SHRINCS/shrincs-bip` at `aba7b302…`, `SHRINCS.md` |
| SHRINCSNET node `doc/p2mr-pqc.md` (P2MR `0xc2`/`0xc4` leaves, P-521 Schnorr, HashCover `OP_CHECKSHRINCS`) | `b3f02cbb89d73cabfd69ca3e81c2c145d735eb79` | https://github.com/shrincsnet/bitcoin-dev/blob/b3f02cbb89d73cabfd69ca3e81c2c145d735eb79/doc/p2mr-pqc.md |
| Node consensus implementation at same commit | `b3f02cbb89d73cabfd69ca3e81c2c145d735eb79` | `src/script/interpreter.cpp`, `src/script/script.h` in `shrincsnet/bitcoin-dev` |
| HashCover BIP draft `bip-checkshrincs.md` (branch `p2mr-checkshrincs`, head resolved 2026-12-27) | `d8af116806fadf8092167b71ec69bda1fa772659` | https://github.com/bitcoin-hashcover/bips/blob/d8af116806fadf8092167b71ec69bda1fa772659/bip-checkshrincs.md |
| Size model (authoritative for all model byte/WU/vB numbers) | this repo | `scripts/ch21_sizes.py` |
| Specimen fixtures and offline verifier | this repo | `scripts/ch21_fixtures.json`, `scripts/ch21_specimens.py` |

**Spec-version note for `ch21_sizes.py` docstring (tidy item, optional in a small PR):** its docstring cites `f6ec72b` in lines 9–10 while its parameters are `4a01ad5` values (same 48 B pk and 548–4,619 / 5,777 B sizes). The node's `test_framework/crypto/shrincs.py` at `b3f02cbb` is byte-for-byte below its header identical to upstream `impl/shrincs.py` at `4a01ad5` (verified SHA-256 `37fd6d8a…13020` of upstream file; see `scripts/vendor/README.md`).

## 3. Required additions (approved scope)

Chapter 21 currently has nine sections (`21.1`–`21.9`) and jumps straight from a one-sentence description of SHRINCS into curve-pairing tables. The approved development adds three bodies of content — **(A) Motivation, threats and why**, **(B) Teach SHRINCS itself first**, **(C) Real hex specimens and byte-level walkthroughs** — plus one accuracy reconciliation (**HashCover BIP-draft vs node element limits**) and the verification-cost hash-count context. Parallel primitives get parallel depth, mechanisms get *why* before *how*, every number gets an upstream derivation, and every term gets defined inline at first use.

### 3A. Motivation, threats and why (new §21.1)

Build on what the book already taught (do not re-derive Shor/Grover):
- Cross-reference Chapter 3's "The Quantum Threat" box and Chapter 4 §4.6.2. Shor's algorithm solves ECDLP (curve private key from public key); Grover's algorithm only square-roots hash work. Reuse Chapter 4's distinction **vulnerable at rest** vs **vulnerable during the spend**.
- Apply it to Taproot accurately: a P2TR output commits to an x-only internal/output key that is public at rest; key-path spends (and P2TR's key-path construction) stay exposed to an elliptic-curve break even when script paths add post-quantum leaves. HashCover's BIP draft Motivation states this explicitly: *"P2TR script paths also gain the opcodes, though P2TR outputs remain vulnerable to an elliptic-curve break via their key path."* Connect to why P2MR (BIP 360; witness v2 `OP_2 <32-byte root>`, no key path) is used for pure PQC combinations.

**Pattern security asymmetry (the central missing explanation in current ch21):**

| Pairing rule | Under a break of the curve (Shor on secp256k1 or P-521) | Under failure of SHRINCS (e.g. signer reuses a state counter, or implementation flaw) |
|---|---|---|
| **A — both must sign** (`OP_CHECKSIGVERIFY` curve, `OP_CHECKSHRINCS`) | Still protected: attacker still needs a valid SHRINCS signature. | Coins unspendable unless attacker/fault includes SHRINCS failure for everyone — a curve key alone cannot rescue. |
| **B — sequential / bound hybrid** | Still protected: SHRINCS signature covers the curve signature too, so a forged curve signature does not suffice. | Curve key alone cannot rescue. |
| **C — either path can spend** | **Only as post-quantum as its weakest live path.** A secp256k1 Taproot key path or a P-521 ECC leaf (`0xc4`) remains spendable by an attacker who breaks that curve. `doc/p2mr-pqc.md` explicitly notes disabling ECC leaves would disable every ECC-only spending path. | Curve path **rescues** funds if SHRINCS signing fails or is disabled. |

Also ground these nuances in the SHRINCS BIP Rationale (*Why not a hybrid scheme?*):
- Concatenation ("both must verify") already keeps authorization unforgeable as long as either component holds. Bird-of-Prey-2 additionally preserves **strong** unforgeability (no new valid signature for an already-signed message) and could save 32 B, but BIP Rationale notes witness data is excluded from Bitcoin txids, so malleating one signature for an already-signed transaction changes neither txid nor authorization — and Bird-of-Prey-2 would require modifying BIP 340 rather than using it as a black box.
- Pairing SHRINCS with a curve key here hedges **scheme/state/implementation failures and curve cryptanalysis**; it is not diversifying away from SHA-256, because BIP 340 itself already uses SHA-256 tagged hashes and SHRINCS is built solely on SHA-256. Hash-based SHRINCS avoids adding a separate lattice hardness assumption (BIP Motivation notes its minimum pk + stateful signature is about 6.26× smaller than ML-DSA-44, noting ML-DSA-44 targets NIST category 2 while SHRINCS targets category 1; category-1 sizing alone is not an apples-to-apples security margin comparison — state both facts together).

### 3B. Teach SHRINCS itself first (new §21.2)

Prerequisites allowed: Chapter 3 hashing/SHA-256, Chapter 7/13 Merkle trees, Chapter 12/13 Taproot and tapscript. Do not assume WOTS+, SLH-DSA, FORS or XMSS notation without building it inline. Keep derivations concrete and tied to exact byte arithmetic.

1. **From one-time chains to a key pair of trees:**
   - One-sentence Lamport intuition, then Winternitz 4-bit chains (each digit 0–15 selects how many times a 16-byte value is hashed; chain length determines size vs hash work).
   - **Stateful WOTS+C:** 32 chains (`WOTS_C_CHAIN_COUNT = 32`, `WOTS_C_CHAIN_BITS = 4`), message digest mapped to 32 digits **ground with a 2-byte counter until their sum is exactly `WOTS_C_CONSTANT_SUM = 240`** (the most likely sum of 32 four-bit digits; exact integer dynamic-programming count over all 16^32 digit sums gives probability 1 in 65.68 per grind attempt, i.e. expected 65.68 tries — computed independently). Size: `2 B counter + 32 × 16 B = 514 B` for the WOTS+C body vs `560 B` (`35 × 16 B`, 32 message + 3 checksum chains) for WOTS-TW — `46 B` or ~8% smaller. Because digits sum to 240, verifier walks a fixed `32 × 15 − 240 = 240` chain steps (constant message-independent chain work; hash-addressing/Merkle parts add fixed overhead per signature structure — verify compression totals in §2 sources, do not hand-wave exact totals). Spec v0.2.0 Rationale notes stateful WOTS+C saves ~8% size at cost of non-SLH-DSA compatibility.
   - **Merkle tree of one-time keys (XMSS / FXMSS):** public root commits to many WOTS+C public keys; a signature carries WOTS+C signature + Merkle authentication path (sibling hashes) + position. **Reusing one leaf to sign two different messages exposes one-time chain values** — counter must never repeat under one key.
2. **Flexible FXMSS shapes (stateful tree):**
   - Tree structure is encoded as **2 bytes** (`shape byte`, `depth byte`, where shape byte `0` = `FXMSS_SHAPE_UNBALANCED` (UXMSS) and `1` = `FXMSS_SHAPE_BALANCED` (BXMSS), verified at `SHRINCS.md` lines 2206–2207) inside the secret key, **not** the public key. Verifier infers leaf height from the indicator byte and walks a shape-agnostic FXMSS verifier. State plainly which tree shapes the spec prescribes (UXMSS and BXMSS) vs which the verifier accepts (flexible FXMSS verifier, forwards compatibility — BIP Rationale).
   - Table of UXMSS vs BXMSS trade-offs from BIP Rationale (personal wallets/single-use/cooperative vs address reuse/L2/persistent identity; compact growing size vs larger fixed size; fast keygen vs slower keygen — note UXMSS depth 31 keygen and BXMSS depth 5 keygen both give 32-leaf budget and share `309,054` compressions in the BIP table, a nice check that table figures are read directly from the spec table rather than guessed).
   - **Up-front budget limit (single-tree XMSS):** all WOTS+C leaves must be built during key generation to compute `sf_root`. Use the BIP's own concrete example: at an optimistic 1 SHA-256 compression per nanosecond (~2^21 WOTS+C keys/s) for 1 minute, about 115 million leaves; a Lightning channel signing 5 new commitment transactions per second exhausts 115 million signatures in **266 days** (BIP Rationale number). High-frequency off-chain signing therefore falls back to the stateless component.
3. **Stateless component (SLH-DSA with non-standard parameters):**
   - Uses NIST FIPS-205 SLH-DSA algorithms (`slh_dsa_sign`/`slh_dsa_verify` correspondence stated in BIP) with SHA-256 and **16-byte (`n = 16`) truncated tweakable hashes** addressed by 22-byte `ADRS` (`pk_seed` padded to 64-byte SHA-256 block midstate; state this only if helpful and verified in spec lines — keep focus on sizes/budget).
   - Parameters: `lg_w = 4` (WOTS-TW `len1 = 32`, checksum `len2 = 3` → `35` chains = `560 B`), `d = 5` layers, `h' = 9` (`h = 45` total hypertree height), `a = 13`, `k = 10` FORS trees. Sizes derived explicitly:
     - `WOTS_TW_CHAINS_SIZE = 35 × 16 = 560 B`
     - One XMSS signature = `560 + 16 × 9 = 704 B` → hypertree = `5 × 704 = 3,520 B`
     - FORS signature = `16 × 10 × (13 + 1) = 2,240 B`
     - SLH-DSA signature = `16 (R) + 2,240 + 3,520 = 5,776 B` → SHRINCS stateless adds 1-byte indicator = **5,777 B**.
   - **Why `2^40` budget instead of standard `2^64`:** signature budget cut buys `7,856 → 5,777 B` (**−26%** vs SLH-DSA-SHA2-128s), 23% fewer average signing compressions and 28% fewer worst-case verification compressions (BIP Rationale). `2^40` is still ~1.1 trillion signatures; BIP estimates **200 years of full 4 MB blocks would use ~0.66%** of one key's stateless budget. Why not cut lower: off-chain volume and adversarial signing-request exhaustion (at 1,000 signatures/second, `2^40` still takes ~35 years; manual-approval signers and rate limits help).
4. **The 48-byte public key, 82-byte secret key, cross-binding and context:**
   - `PK = pk_seed (16 B) || sl_root (16 B) || sf_root (16 B)` = **48 bytes**, in that order (`shrincs_pubkey_from_seckey` in spec returns `shrincs_seckey[32:64] + shrincs_seckey[66:82]`).
   - Serialized secret key is **82 bytes** = `sk_seed (16) || sk_prf (16) || pk_seed (16) || sl_root (16) || sf_structure (2) || sf_root (16)` — **it does not contain the state counter**. The counter is external state the signer must track durably (`shrincs_sign` inputs include `state_ctr: Optional[UInt64]`).
   - **Two-way root binding (verified in spec code lines 3212, 3219, 3298 and negative-tested on real specimens):**
     - Stateless signature actually signs **`sf_root + message`** (`slh_dsa_sign(sf_root + message, ...)` and `slh_dsa_verify(sf_root + message, ...)`).
     - Stateful message hash/PRF input includes `bound_message = to_bytes(0,1) || to_bytes(len(ctx),1) || ctx || sl_root || message`.
     - Neither half's signature can be transplanted to another keypair that shares only one root, and `ctx` prevents cross-protocol replay (`ctx` max 255 bytes; longer returns/rejects `Err(ContextTooLong())`).
   - Context in Bitcoin pairings differs by proposal: HashCover `OP_CHECKSHRINCS` uses `ctx = "bitcoin/tapscript"` and `key_version = 0x03`; SHRINCSNET PQC leaf `0xc2` uses **empty context** and `key_version` equal to the key type (`0x01`, `0x03`, `0x07`). State this contrast explicitly (our specimens verify negative context tests on both).
   - **Provably disabling stateful signing:** setting `sf_root` to a public constant such as `zeros(16)` prevents stateful root recomputation from matching except with negligible probability, leaving the stateless path working (BIP Rationale *Isn't statefulness unsafe?*; already settled in shrincs.review tasks `TASK-110427` and `TASK-116950`, both `done` — cite findings from those tasks once linked on the issue).
   - **Counter persistence timing (important update to existing warning box and §"Signing in Practice"):**
     - At `4a01ad5` (L2992), spec said increment in persistent storage *before returning an FXMSS signature to the caller*. `shrincs.review` finding **`FND-005955` (accepted)** showed that phrasing contradicts L2993 / `docs/state.md` L38 and leaves a crash window enabling one-time key reuse.
     - At `aba7b30` (`PIN-R4-bip-src`, `SHRINCS.md` L2992), wording is tightened to **increment the state counter in persistent storage _before computing_ an FXMSS signature** (and record exhaustion before signing when the last usable counter would be exceeded; pass `None` afterwards for stateless).
     - Ownership and action (avoids overlapping PR spans): the **§21.2 issue PR** updates only the `box warning` "The Counter Must Be Saved First" block inside `#two-signature-types` (its warning box lives there, which becomes `21.4` after foundation merge) to state the rule as **persist the advanced counter durably before computing the stateful signature** (and record exhaustion before signing with the last counter), citing `SHRINCS.md` at `aba7b30` plus `FND-005955`. The **§21.10 (`signing-in-practice`) PR** updates only the pseudo-code comment `# save before the signature leaves the device` → `# persist before computing the stateful signature` and its own section's paragraph on counter saving. Our pseudo-code call order already runs `state.persist(i + 1)` before `shrincs_sign_stateful` — preserve it. Keep the seed-backup recovery rule: if counter state is lost, uncertain, or older than current use, implementation MUST refuse stateful signing and sign stateless.
5. **Indicator byte and exact stateful size formula (make offsets unmistakable):**
   - First byte of any bare SHRINCS signature is `indicator`:
     - `indicator == 255` (`0xff`, equal to `FXMSS_HEIGHT`): **stateless**, exact length `5,777 B`.
     - `0 <= indicator < 255`: **stateful leaf at height `indicator`**, authentication-path depth `D = 255 − indicator`. Exact total length:
       `S = 1 (indicator) + 16 (R) + ceil(min(D, 64) / 8) (leaf index bytes) + 2 + 512 (WOTS+C body) + 16·D (auth path nodes)`.
     - Minimum `S = 548` at `D = 1` (`indicator = 254 = 0xfe`); maximum `S = 4,619` at `D = 255` (`indicator = 0`). Verify formula assertions in `ch21_specimens.py` (`stateful_length_for_indicator`).
     - Keep two separate 2-byte/1-byte fields distinct in prose: the outer `leaf index` (`ceil(min(D,64)/8)` bytes) vs the inner **2-byte big-endian WOTS+C grind counter** inside the FXMSS/WOTS+C signature body.
     - Why HashCover can omit a hash-type byte without ambiguity: indicator byte fixes exact `S`, so an item of length `S` is bare signature (`hash_type = 0` internally, i.e. `SIGHASH_DEFAULT`) and an item of length `S + 1` carries a trailing hash type that must not be `0x00` (HashCover BIP step 5).
   - Fixed single parameter set rationale (3 BIP reasons in 3 bullets): misuse resistance, verifier simplicity/integration/testing, and privacy (avoid wallet fingerprinting via parameter-set diversity).
   - **Name-collision note (small `box warning` or `box history`):** another, incompatible scheme ("family B") is also called SHRINCS (`BlockstreamResearch/shrincs-specification` family B, also in Blockstream's `libshrincs` C/Rocq work). This chapter teaches **the draft BIP PR #2407 SHRINCS** (v0.2.0 by conduition, Ethan Heilman, Mikhail Kudinov, Oleksandr Kurbatov, Jonas Nick and remix7531 — v0.1.0 early draft to bitcoin-dev 2026-08-26, PR #2407 opened 2026-12-10). Do not mix parameters, sizes or signatures from the family-B spec. Reference Python implementation calls itself demonstration-only and non-production; `SHRINCS` security proof is work-in-progress (BIP Abstract). Never reintroduce or describe the node Tripwire as active.

### 3C. Real hex specimens and byte-level walkthroughs (new §21.3 + walkthroughs in §21.6/§21.7 and reconciliation in §21.8)

All specimens are **real confirmed regtest transactions** on a fresh chain mined by `shrincsnet/bitcoin-dev` @ `b3f02cbb` with `-testactivationheight=p2mr@1 -testactivationheight=hashcover@1`. Every spend below was accepted by RPC `testmempoolaccept`, accepted by `sendrawtransaction`, confirmed in a block, and its prevout verified spent (`gettxout` = `None`). Fixtures are committed in `scripts/ch21_fixtures.json` and verified offline by `scripts/ch21_specimens.py`.

- **Disclose provenance honestly and compactly:** regtest network only, `1,000,000` sat (0.01 BTC test coin, zero value) prevouts, deterministic throwaway test seeds (fixed seed strings used only for reproducible public regtest fixtures; scripts contain public keys only and fixtures contain no secret keys or signing state). Pin node commit `b3f02cbb89d73cabfd69ca3e81c2c145d735eb79` and SHRINCS reference commit `4a01ad55578d83931ffa4b29f6a8931691725a12`.
- **The tree (`OP_2 <32-byte root>`, witness version 2, P2MR):**
  - Address `bcrt1z4lpp4u9jannp4wq47snc3lsqqdw395g8cwf8tx7tcrdef4pd68aql3ltd3` (regtest bech32m `bcrt1z`; mainnet equivalent prefix `bc1z`, signet/testnet `tb1z` — verify bech32m encoding rule against Ch. 12 bech32m text or compute with a script before adding addresses in other networks).
  - `scriptPubKey` (34 B): `5220afc21af0b2ece61ab815f42788fe00035d12d107c392759bcbc0db94d42dd1fa` = `0x52` (`OP_2`, witness version 2) + `0x20` (push 32) + root `afc21af0…d1fa`. Explain no internal key, no key path.
  - Four leaves (full hex in specimen tables below): `secp256k1` (`0xc0`, 34 B script), `p521` ECC leaf (`0xc4`, 68 B), `secp256k1+SHRINCS` (`0xc0`, 84 B Pattern A script), `p521+SHRINCS` PQC leaf (`0xc2`, 118 B type `0x03` script).
  - **Control block bridge box (must include):** every control block in this 4-leaf tree is **65 B** = 1 control byte + `2 × 32 B` sibling hashes (tree depth 2; control byte rule per `doc/p2mr-pqc.md` lines 57–70: lowest bit of first byte must be 1 and other seven bits are the leaf version, giving table control bytes `0xc0 → 0xc1`, `0xc2 → 0xc3`, `0xc4 → 0xc5` — matching our real control bytes `0xc1`, `0xc5`, `0xc3`). Connect to Chapter 13 §"The Control Block": a two-leaf tree (depth 1) has a **33 B** control block, which is what the model rows in §"Sizes and Fees" assume. Every real row in our tables differs from that model row by exactly `+32 WU` for the extra sibling hash (plus `+1 WU` for `0xc4`'s optional hash type in the ECC-leaf spend — show both terms explicitly).
- **Walkthroughs to write from the verifier's exact numbers (never hand-count hex):**
  - **Pattern A walkthrough (in renumbered §21.6, anchor `with-secp256k1`):**
    1. Counter 0 stateful spend (`patternA_stateful_c0`): witness `[548, 64, 84, 65]` → stack elements bottom-to-top in Chapter 2/13 stack order (Script Lab already shows BIP 340 pushed on top and popped by `OP_CHECKSIGVERIFY` — keep witness table order consistent with §21.6.1's existing witness table order and label "bottom of stack first"). Decode the 548-byte SHRINCS signature field-by-field from the offsets in the generated table (`indicator 0xfe`, `R`, `leaf index`, `grind counter`, `512 B` WOTS+C chains, `1 × 16 B` auth node). Show witness stack weight formula `1 + (3+548) + (1+64) + (1+84) + (1+65) = 768 WU = 192 vB` (length prefix 3 B for 548 B element, 1 B for elements ≤252 B — explain CompactSize `0xfd` threshold from Ch. 1/Ch. 8). Also give full-tx weight/vsize (`1,098 WU = 275 vB`) and explain why full-tx vB differs from input-witness vB (version, marker/flag, input outpoint/sequence, output, locktime — base 82 B → `4×82 + 2 + 768 = 1,098 WU`).
    2. Counter 1 spend on same key (`patternA_stateful_c1`): indicator `0xfd` (`D = 2`), length **564 B** = 548 + 16 (one extra 16 B auth node), input witness `784 WU` (`196 vB`), full tx `1,114 WU = 279 vB`. Show the two first-40-byte headers side by side in hex so the reader sees byte `0xfe → 0xfd` and the added node. State that the counter advanced **1 → 2** (persisted) and never reused leaf position.
    3. Restored-from-backup stateless spend on the **same 84-byte leaf and same 48-byte public key** (`patternA_stateless_restore`): SHRINCS signature now **5,777 B** starting `0xff` (`indicator ‖ R(16) ‖ FORS(2,240) ‖ hypertree(3,520)`); input witness `5,997 WU` (`1,499.25 vB`), full tx `6,327 WU` (`1,582 vB`); verifier checks against `sl_root` bound to `sf_root` (`sf_root + m`) under context `"bitcoin/tapscript"` and `key_version = 0x03`. Explain why this spend is 10.54× larger on the SHRINCS signature (`5,777 / 548 ≈ 10.54`, BIP's ratio) yet uses the exact same public key and script.
  - **Pattern B / P-521 walkthrough (in renumbered §21.7, anchor `with-p521`):**
    - Type `0x03` in `0xc2` leaf (`patternB_p521_0x03`): full 118-byte script `4c 73 03 <48 B> <66 B> ac` segmented with byte offsets (`4c` OP_PUSHDATA1, `73` = 115 length, `03` type bitmask `0x01 | 0x02`, 48 B SHRINCS key, 66 B P-521 key, `ac` OP_CHECKSIG). Note key ordering ("keys strongest first; signatures weakest first") and per `doc/p2mr-pqc.md` lines 101–103 only types `0x01`, `0x03` and `0x07` are defined in `0xc2` leaves while other type bytes (such as `0x05`) are unknown key types — a check with an unknown key type and non-empty signature succeeds in consensus, though relay policy treats it as non-standard (so the existing Script Lab note on `0x05` is accurate; leave it unchanged).
    - Combined witness item **681 B** = `132 B` P-521 Schnorr `e` of `m` (`key_version = 0x03`, `hash_type = SIGHASH_ALL = 0x01`) ‖ `548 B` SHRINCS signature `s` of `164-byte m ‖ e` with **empty context** ‖ `1 B` hash type `0x01` (mandatory and non-`0x00` in `0xc2`). Explain why PQC leaf hash type is mandatory (SHRINCS size varies and cannot by itself tell parser whether trailing byte is hash type — `p2mr-pqc.md` line 110–112). Show witness weight `1 + (3+681) + (1+118) + (1+65) = 870 WU = 217.5 vB` (full tx `1,200 WU = 300 vB`) and reconcile to model's 838 WU by `+32 WU` control block.
    - Add a short verified note on our **negative tests** run in `ch21_specimens.py` (19 negative assertions): presenting this real `0x03` SHRINCS half with context `"bitcoin/tapscript"` instead of `""` returns False; flipping one bit in `e` inside `m ‖ e` makes `s` fail (binding proof P1 executed on real bytes); wrong `key_version` message fails. For Pattern A stateful/stateless specimens, wrong context, wrong `key_version` and single-bit flips also fail.
    - Also mention the real ECC leaf `0xc4` spend (`p521_ecc`) in §21.7.4 (anchor `p521-pattern-c`): 68 B script, **133 B** witness item (`132 + 0x01` hash type — contrast with optional 132 B without hash type in ECC leaf table at `doc/p2mr-pqc.md` line 158–163), control byte `0xc5`, control block 65 B → input witness `270 WU` (`67.5 vB`) vs model's 237 WU (`+32` control block `+1` hash type); 520-byte element limit in `0xc4` and 50-unit sigop budget.
- **Sizes and Fees section reconciliation box (in renumbered §21.8, anchor `sizes-and-fees`):**
  - Keep the existing model table (in §21.8 after renumbering) untouched (verifier asserts all 12 rows equal `ch21_sizes.py` values: A `[736, 5965]` secp, `[842, 6071]` P-521; B `[736, 5965]` secp, `[838, 6067]` P-521; C SHRINCS `[637, 5866]` secp, `[639, 5868]` P-521 — and JS widget model diff-tested equal on A/B/Cs for 548 and 5,777 B on both curves, 12/12 combinations).
  - Add a compact table mapping each real specimen's input-witness WU to its model row and the exact delta (`+32` or `+33` WU) with a one-line reason, plus full-tx vsize column clearly labelled as including the 1-in/1-out transaction envelope (not comparable to P2TR key-path witness-only 66 WU figures without stating envelope difference).

### 3D. HashCover accuracy reconciliation (small edits to existing `three-patterns` section, `sizes-and-fees` relay-limit sentence, and L5 answer)

Current ch21 is vague ("may start with stack elements over 520 bytes") or conflates layers. Replace with three explicit layers in both formats (and update L5 question/solution if L5 asks how HashCover changes the 520-byte limit — keep L5 prompt phrasing sensible and update its answer text consistently):

1. **Current HashCover BIP draft (`bip-checkshrincs.md` @ `d8af116806fa…`):**
   - For a tapscript containing `OP_CHECKSHRINCS*` anywhere (static scan including unexecuted branches, like BIP 342 `OP_SUCCESSx`), consensus limit `MAX_SCRIPT_ELEMENT_SIZE` is raised from 520 B to **6,000 B** for **initial witness stack elements and pushes**; **copying, moving, hashing and comparing are allowed normally** (with opcode operand constraints like 4-byte numerics kept).
   - Rationale from BIP: stack memory at 6,000 B × 1,000 stack items can reach **6 MB** (vs 520 kB at 520 B); `OP_DUP OP_SHA256 OP_DROP` can hash/copy ~11.5× more bytes per script byte than before; BIP explicitly **rejected** "unbounded, non-copyable elements" because classifying which opcodes copy (`OP_TOALTSTACK`, `OP_2ROT`, `OP_ROLL` etc.) is fragile, and rejected chunking signatures across stack elements because witness-driven parsing complicates static analysis. 6,000 B gives modest headroom over the largest signature with hash type (5,778 B).
   - Sigops budget: non-empty signature to a 48-byte key decrements BIP 342 budget by **750** if `sig[0] == 255`, else **75** (charged **up front from the indicator byte before hashing**; 75 = 1.5× BIP 342's 50, 750 = 15×, per BIP Rationale; initial validation weight budget is serialized witness-stack byte length + 50 per `interpreter.cpp` L2379/L2420 and `VALIDATION_WEIGHT_OFFSET = 50` in `script.h`). Keys other than 48 bytes cost 0 (unknown key type) and non-standard relay.
2. **SHRINCSNET node branch @ `b3f02cbb` (the implementation our regtest specimens ran on):**
   - Implements an **earlier/superseded large-element rule set** (confirmed by shrincs.review finding **`FND-040352`** on `52785a92` and by our own read of `src/script/interpreter.cpp` at `b3f02cbb`): when `large_elements` applies, initial stack element check is **skipped (no fixed initial cap in consensus code)** — comment in `interpreter.cpp` around L2234 says "and no limit in a tapscript that contains OP_CHECKSHRINCS*" — BUT `IsLarge` (around L457–466) forbids any opcode from producing/copying an element `> 520 B` (copy opcodes fail on them) and rejects a script whose final stack element is large. Element size limit in PQC leaf `0xc2` remains `MAX_P2MR_PQC_SCRIPT_ELEMENT_SIZE` (6,000 B) via `MaxScriptElementSize`.
   - State plainly that BIP draft and `b3f02cbb` node differ on element cap/copyability, and cite both commits. (If your PR touches a sentence that says "scripts with `OP_CHECKSHRINCS` may start with stack elements over 520 bytes", it is true in both — keep and refine with the exact caps/rules rather than deleting existing accurate content.)
3. **Relay policy limit (policy vs consensus — house rule ch17-004):**
   - Policy only: unmodified Core limits tapscript stack items to **80 B** for standard relay, which would block SHRINCS spends from relaying. HashCover BIP `Policy` section and `doc/p2mr-pqc.md` describe reference node policy raising that limit to **5,778 B** (stateless 5,777 B + 1 hash-type byte) for tapscripts containing `OP_CHECKSHRINCS*`; other tapscripts keep 80 B. Our §"Sizes and Fees" sentence "HashCover's relay limit … is 5,778 bytes per stack item" should say **standardness/relay policy limit** (5,778 B in reference/SHRINCSNET policy; the BIP draft itself states it specifies no relay policy, while its reference implementation applies 5,778 B) and distinguish it from consensus element limits.

### 3E. Verification Cost section addition (in renumbered §21.9, optional add-on in that section issue)

Keep existing SHRINCSNET ms table labelled clearly as the author's estimates (unmeasured; `doc/p2mr-pqc.md` says not measured). Add BIP v0.2.0's algorithmic SHA-256 compression table alongside:
- Stateful SHRINCS verify: **255–509** SHA-256 compressions (max C/B **0.465**).
- Stateless SHRINCS verify: **467–2,792** compressions (max C/B **0.483**).
- BIP 340 benchmark comparison quoted in BIP: about **127** compression calls equivalent for a 64-byte signature → **1.98** C/B (`127 / 64 ≈ 1.98`). State these are hash-compression-equivalent comparisons from one benchmark with libsecp256k1's SHA-256 implementation, not a cross-machine wall-clock ratio.
- Signing/keygen contrast (explains why signers cache and why stateless signing on low-power devices is heavy): stateless average sign **1,707,229** compressions vs UXMSS depth-31 stateful average sign **16,510** (`103.41×` ratio `1707229 / 16510`, computed — state as `about 103×` fewer compressions for stateful average signing). Hardware wallets can prune SLH-DSA hypertree to trade stateless budget for speed only if key regeneration reproduces the same pruning strategy (BIP Rationale hardware-wallets paragraph).
- Explain why 75 vs 750 sigops in HashCover exist (1.5× / 15× BIP 340's 50, indicator-charged up front) and why SHRINCSNET PQC/ECC leaves keep 50 per non-empty check (`doc/p2mr-pqc.md` line 80–84) — do not assert a block-time number without labelling it as the doc's unmeasured estimate (existing ch21 already labels the 15–20 s block figure as unmeasured — preserve that caveat).

## 4. Fixed section numbering, anchors and labels (merge foundation renumber FIRST)

To let multiple PRs proceed in parallel without merge collisions on headings, land one tiny **foundation renumber PR first** that only shifts existing section numbers and `§21.x` link text: every existing section `21.1`–`21.9` becomes `21.4`–`21.12` (so `21.3.x` → `21.6.x` and `21.4.x` → `21.7.x`), **preserving every existing HTML `id` and LaTeX `\label` and moving no blocks**. LaTeX `\section`/`\subsection` numbers are automatic; verify the rendered PDF shows `21.4`–`21.12`. New sections then take reserved `21.1`, `21.2`, `21.3` inserted cleanly before `<h2 id="two-signature-types">` without touching existing lines.

Final numbering map (foundation PR does no block moves and adds no prose):

| Final number | Section | HTML `id` | LaTeX `\label` |
|---|---|---|---|
| 21.1 | **Why Pair SHRINCS with a Curve?** (new) | `why-pair-shrincs` | `sec:shrincs-why-pair` |
| 21.2 | **How SHRINCS Works: Two Signers Under One Key** (new — cross-refers to §21.4's two-signature size table or cites sizes directly from §21.2 formulas so reader never needs undefined size ahead) | `how-shrincs-works` | `sec:shrincs-how` |
| 21.3 | **The Specimen: A Four-Leaf P2MR Tree on Regtest** (new — tree, scripts, keys, txids, bridge box) | `specimen` | `sec:shrincs-specimen` |
| 21.4 | Two SHRINCS Signature Types (was 21.1) | `two-signature-types` | `sec:shrincs-sig-types` |
| 21.5 | Three Ways to Combine Them (was 21.2 — HashCover reconciliation edits here) | `three-patterns` | `sec:shrincs-patterns` |
| 21.6 | SHRINCS with secp256k1 (was 21.3; subsections `21.6.1–21.6.3`) | `with-secp256k1` | `sec:shrincs-secp` |
| 21.7 | SHRINCS with P-521 (was 21.4; subsections `21.7.1–21.7.4`) | `with-p521` | `sec:shrincs-p521` |
| 21.8 | Sizes and Fees (was 21.5 — reconciliation box + relay-limit wording) | `sizes-and-fees` | `sec:shrincs-sizes` |
| 21.9 | Verification Cost (was 21.6 — compression counts & 75/750 rationale) | `verification-cost` | `sec:shrincs-verify` |
| 21.10 | Signing in Practice (was 21.7 — pseudo-code persist-before-computing comment edit here; warning box edit belongs to §21.2 PR as specified above) | `signing-in-practice` | `sec:shrincs-signing` |
| 21.11 | Side by Side (was 21.8) | `side-by-side` | `sec:shrincs-side-by-side` |
| 21.12 | What We Learned (was 21.9) | `what-we-learned` | `sec:shrincs-learned` |

**Foundation PR checklist (single small PR touching only ch21 + preface bullet):**
- Renumber HTML `<span …>21.x</span>` and `<h3>` `21.x.y` text and `21.3.x`/`21.4.x` links' text (`§<a href="#secp-pattern-a">21.3.1</a>` → `21.6.1`) for every number in `ch21.html`. Do not change `id` attributes.
- Renumber LaTeX section numbering: LaTeX auto-numbers `\section` by chapter — verify `\setcounter` isn't manually fixing section numbers in ch21 (it isn't, labels auto-number) — in LaTeX only prose `Section~`/`§` references if any need manual updates; verify rendered PDF numbers 21.4–21.12.
- Update preface bullet at `bitcoin-transactions.tex` L12931 to mention SHRINCS construction, motivation, and real regtest specimens (and update matching HTML preface description if `frontmatter.html` describes ch21 — check before editing and update both formats).
- Update `scripts/ch21_chapter.tex` identically to LaTeX chapter block.

**Parallel PR non-collision rule after foundation merges:** each issue PR edits **only its assigned section's `<h2>…next <h2>` span** (or named subsection span) and appends its **own pre-assigned exercises** at the end of the corresponding exercise group — never renumber existing exercise IDs `L1–L5`, `H1–H3`, `P1–P2`, `C1–C2`, `B1` or touch another issue's lines. Reserved new exercise IDs:
- §21.1 (Motivation) → **P3** (Pattern A/B vs C security under curve break vs SHRINCS state-reuse proof/reasoning) and **C3** (connect Ch. 4/12 quantum exposure and Taproot key path/P2MR to the Pattern C weakest-leaf rule).
- §21.2 (SHRINCS itself) → **L6** (indicator byte meaning for `0xfe` and `0xff`), **L7** (name-collision: which SHRINCS this chapter teaches), **H4** (compute exact `S` for indicators `254` (`0xfe`) and `0` (`0x00`) using the length formula and verify 548 and 4,619 — assert formula values in code!), **H5** (compute 5,777 B stateless layout sum `1+16+2240+3520` and the `7,856` SLH-DSA-128s difference).
- §21.3 / walkthroughs → **H6** (compute input witness weight of real Pattern A counter-0 items `[548, 64, 84, 65]` and reconcile to model's 736 WU, and explain why control block is 65 B), **C4** (reconcile real `0x03` 681 B combined signature to its 870 WU input witness vs 838 WU model row, and explain `P1` binding using the real `m ‖ e` test).

## 5. Specimen data reference (verified by `scripts/ch21_specimens.py`)

Run `python3 scripts/ch21_specimens.py` (Python ≥ 3.11) for the full check. The script exits 1 on any failure and currently verifies all 6 real confirmed regtest spends plus **19 negative falsification tests**, checks all 12 rows of the existing chapter size table against `scripts/ch21_sizes.py`, and asserts the transaction weight identity `full_weight = 4 × base_bytes + 2 + input_witness_weight` and equality with node RPC `decoderawtransaction` weight/vsize.

### Tree leaves (fixed public keys, 4-leaf tree, root given above)

| Leaf | Leaf version | Script length | Full leaf script hex | Control byte / control-block length |
|---|---:|---:|---|---|
| `secp256k1` | `0xc0` | 34 B | `204f6a896f25d24ab6e1b1be74342e8dca8eee99e3e4e247831aad23a87f32c9e8ac` | `0xc1` / 65 B |
| `p521` | `0xc4` | 68 B | `420160af535a47744cd226639e7e102cc1333e1987c0a71a5bde2ddd650810e7a4c127250123c7a0c92f42a63349a8d73a6cd77809de239f141a834bf41f316f77880eac` | `0xc5` / 65 B |
| `secp256k1+SHRINCS` | `0xc0` | 84 B | `204f6a896f25d24ab6e1b1be74342e8dca8eee99e3e4e247831aad23a87f32c9e8ad30b10126e12fa8ea9820ef690f0eb9e1f0853ef821bde0bf177d65255b1f53b8d5077704c6f287e4febe08a9ebad7961f3d2` | `0xc1` / 65 B |
| `p521+SHRINCS` | `0xc2` | 118 B | `4c7303331fc37839fd82e92f94f8f20f288b53097aeb02577fd0359a7677a56cfc547a571db65a880e02f940406268c2107db40160af535a47744cd226639e7e102cc1333e1987c0a71a5bde2ddd650810e7a4c127250123c7a0c92f42a63349a8d73a6cd77809de239f141a834bf41f316f77880eac` | `0xc3` / 65 B |

### Six confirmed spends — full txids, witness sizes and weights

| Fixture ID | Leaf (control byte) | Real chain `txid` (full, non-witness hash) | Block height | Witness item sizes (bottom of stack first) | Input witness WU (vB) | Full tx WU (vB) | Model WU → Δ WU |
|---|---|---|---:|---|---:|---:|---:|
| `secp_everyday` | `secp256k1` (`0xc1`) | `9232fb6cd0c10679152e9a549726ec2fc541ea1f4bd9bd49bb573eca6b8d0794` | 103 | [64, 34, 65] | 167 WU (41.75 vB) | 497 WU (125 vB) | 135 → +32 WU |
| `p521_ecc` | `p521` (`0xc5`) | `477c8a4f8dee0bda8afe1f640b840345697469b497b11da764673177d2777558` | 103 | [133, 68, 65] | 270 WU (67.5 vB) | 600 WU (150 vB) | 237 → +33 WU |
| `patternA_stateful_c0` | `secp256k1+SHRINCS` (`0xc1`) | `ea37e4495b2f15b898b79f075c89c31f2e6dd94e350284dc0c519193e5a4e99f` | 103 | [548, 64, 84, 65] | 768 WU (192.0 vB) | 1098 WU (275 vB) | 736 → +32 WU |
| `patternA_stateful_c1` | `secp256k1+SHRINCS` (`0xc1`) | `af92913f738e7c6cdf366827e356ea1d08e00efa44975d3b7d6f0d2c0dcb0c9f` | 103 | [564, 64, 84, 65] | 784 WU (196.0 vB) | 1114 WU (279 vB) | 752 → +32 WU |
| `patternB_p521_0x03` | `p521+SHRINCS` (`0xc3`) | `fe4a4b40c1014e0ad6b388f766688829adfe38a2b9037496a197a30c16a42f18` | 103 | [681, 118, 65] | 870 WU (217.5 vB) | 1200 WU (300 vB) | 838 → +32 WU |
| `patternA_stateless_restore` | `secp256k1+SHRINCS` (`0xc1`) | `85361b76d2c0eaf127ed7eb2a0f76e96bbc1c275c87aa7dd7eb2775882c5b2d2` | 103 | [5777, 64, 84, 65] | 5997 WU (1499.25 vB) | 6327 WU (1582 vB) | 5965 → +32 WU |

### Key public values (full hex — verify by running the offline script)

- 48-byte SHRINCS public key on Pattern A leaf (same key for counter 0, counter 1 and stateless restore): `b10126e12fa8ea9820ef690f0eb9e1f0853ef821bde0bf177d65255b1f53b8d5077704c6f287e4febe08a9ebad7961f3`
- 32-byte x-only secp256k1 public key on Pattern A leaf: `4f6a896f25d24ab6e1b1be74342e8dca8eee99e3e4e247831aad23a87f32c9e8`
- Pattern B type `0x03` key's 48-byte SHRINCS part: `331fc37839fd82e92f94f8f20f288b53097aeb02577fd0359a7677a56cfc547a571db65a880e02f940406268c2107db4`
- Pattern B type `0x03` key's 66-byte P-521 public key part: `0160af535a47744cd226639e7e102cc1333e1987c0a71a5bde2ddd650810e7a4c127250123c7a0c92f42a63349a8d73a6cd77809de239f141a834bf41f316f77880e`

### SHRINCS signature field offsets (offsets relative to bare SHRINCS signature byte 0 unless noted)

**patternA_stateful_c0** — total 548 B, indicator byte `0xfe`; first 40 bytes hex `fe9f369007e161ca46f0ceec5caece04ba01007322d4f66f392be34655f13d3d92ac779f5d66ab7a`:

| Field | Offset range `[start:end)` | Length |
|---|---|---:|
| indicator 0xfe (leaf height 254, depth D = 255 - 254 = 1) | `[0:1)` | 1 B |
| randomizer R | `[1:17)` | 16 B |
| leaf index (1 B, big-endian) | `[17:18)` | 1 B |
| WOTS+C grind counter (2 B big-endian) | `[18:20)` | 2 B |
| WOTS+C one-time signature (32 chains x 16 B) | `[20:532)` | 512 B |
| Merkle authentication path (1 x 16 B nodes) | `[532:548)` | 16 B |

**patternA_stateful_c1** — total 564 B, indicator byte `0xfd`; first 40 bytes hex `fda1b9b1515a57dbe82d7b91dd9d37da55010052f48b8e1a92e502993ef974dafc1208379703f87e`:

| Field | Offset range `[start:end)` | Length |
|---|---|---:|
| indicator 0xfd (leaf height 253, depth D = 255 - 253 = 2) | `[0:1)` | 1 B |
| randomizer R | `[1:17)` | 16 B |
| leaf index (1 B, big-endian) | `[17:18)` | 1 B |
| WOTS+C grind counter (2 B big-endian) | `[18:20)` | 2 B |
| WOTS+C one-time signature (32 chains x 16 B) | `[20:532)` | 512 B |
| Merkle authentication path (2 x 16 B nodes) | `[532:564)` | 32 B |

**patternA_stateless_restore** — total 5777 B, indicator byte `0xff`; first 40 bytes hex `ff030921126f3906739478b27bf3a5705c31c7e1bc4091735f60d94462f585c0d1d2cd9c9f9641fe`:

| Field | Offset range `[start:end)` | Length |
|---|---|---:|
| indicator (0xff = stateless) | `[0:1)` | 1 B |
| randomizer R | `[1:17)` | 16 B |
| FORS signature (k=10 trees, 14 x 16 B each) | `[17:2257)` | 2240 B |
| SLH-DSA hypertree (d=5 XMSS sigs of 560 + 9*16 = 704 B each) | `[2257:5777)` | 3520 B |

**`patternB_p521_0x03` — 681-byte combined witness item split** (SHRINCS `s` sits inside it starting at item byte 132):

| Part of combined item | Offset range in combined item | Length |
|---|---|---:|
| P-521 Schnorr signature e of m | `[0:132)` | 132 B |
| SHRINCS signature s of m||e (empty context, 548 B) | `[132:680)` | 548 B |
| hash type byte (0x01, mandatory in PQC leaf) | `[680:681)` | 1 B |

Inner SHRINCS `s` sub-offsets (both within bare `s` and within the 681-byte combined item):

| Field in `s` | Offset range in bare `s` | Offset range in combined item | Length |
|---|---|---|---:|
| indicator 0xfe (leaf height 254, depth D = 255 - 254 = 1) | `s[0:1)` | `[132:133)` | 1 B |
| randomizer R | `s[1:17)` | `[133:149)` | 16 B |
| leaf index (1 B, big-endian) | `s[17:18)` | `[149:150)` | 1 B |
| WOTS+C grind counter (2 B big-endian) | `s[18:20)` | `[150:152)` | 2 B |
| WOTS+C one-time signature (32 chains x 16 B) | `s[20:532)` | `[152:664)` | 512 B |
| Merkle authentication path (1 x 16 B nodes) | `s[532:548)` | `[664:680)` | 16 B |

**Full-size specimen policy for PR authors:** print full txids, full `scriptPubKey`, full 48-byte SHRINCS public keys and full 64/132-byte signatures in parse tables or byte-offset tables (≤16 bytes per hex cell row, with offset column) so nothing a reader needs to verify is truncated with `…`. In running prose a shortened prefix may be used only when full hex sits in the adjacent table and the shortened form is explicitly marked with `…` (or avoid ellipsis altogether — house rule: mathematical/reproducible objects get full values). For 5,777-byte stateless signatures, show the **first 32–64 bytes** plus complete structural field offsets and lengths, and state clearly the table shows the header and structure while `scripts/ch21_fixtures.json` carries every byte and `ch21_specimens.py` verifies the whole signature — never imply 40 bytes are the whole signature.

## 6. Curated existing shrincs.review findings (already researched — cite, do not re-ask)

These records were checked via shrincs.review's read-only MCP search/`get` on 2026-12-27. Findings are peer-reviewed research on specific pinned commits — **read each finding and check its commit pin before applying it to `b3f02cbb`** (several cite `52785a92` or R1 node pin `d8b78453`, which predate or differ from `b3f02cbb`). Public record URL pattern `https://shrincs.review/findings/<ID>/` verified HTTP 200.

| ID | State | Commit pin noted in finding | Relevance to Chapter 21 |
|---|---|---|---|
| `FND-005955` | accepted | SHRINCS.md at `4a01ad5` era (`L2992`) | Counter persistence before returning vs before computing (`aba7b30` fixes wording). https://shrincs.review/findings/FND-005955/ |
| `FND-040352` | accepted | `shrincsnet/bitcoin-dev` `52785a92` | Node enforces earlier `bip-checkshrincs` element rules (unbounded/non-copyable) vs 6,000 B BIP draft — matches our code check at `b3f02cbb`. https://shrincs.review/findings/FND-040352/ |
| `FND-041666` | accepted | `shrincsnet/bitcoin-dev` `52785a92` | PSBT / `SignTransaction` / standard flags omit HashCover flags at that commit — directly affects ch21's "PSBT / signing tools" claims for secp256k1 SHRINCS. Re-check at `b3f02cbb` in new question Q1 below. https://shrincs.review/findings/FND-041666/ |
| `FND-041667` | accepted | `shrincsnet/bitcoin-dev` `52785a92` | `libbitcoinkernel` verification flags omit HashCover flags (`btck_script_pubkey_verify` acceptance concern at that commit). https://shrincs.review/findings/FND-041667/ |
| `FND-042842` | accepted | `shrincsnet/bitcoin-dev` `52785a92` | `MAX_OPCODE` left at `OP_NOP10` while opcodes assigned `0xd2–0xd4` — affects `ParseScript`/`HasValidOps` at that commit (verify at `b3f02cbb` locally before claiming). https://shrincs.review/findings/FND-042842/ |
| `FND-046465` | accepted | `shrincsnet/bitcoin-dev` `52785a92` | `psbtbumpfee` budgets zero signature headroom for HashCover Taproot `OP_CHECKSHRINCS*` inputs (fee-bumping practical issue!). https://shrincs.review/findings/FND-046465/ |
| `FND-040940` | accepted | `shrincsnet/bitcoin-dev` `52785a92` | `DummySignatureChecker` omits `CheckShrincsSignature` (script verification without tx checker fails SHRINCS checks at that commit). Re-check at `b3f02cbb` in new question Q2 below. https://shrincs.review/findings/FND-040940/ |
| `FND-000969` | accepted | R1 node pin `d8b78453` | `0xc2` PQC leaf malformed-key handling and unknown-key 50 weight divergence from CHECKSIGMUX draft (consensus details for §21.7 leaf rules). https://shrincs.review/findings/FND-000969/ |
| `FND-085055` | accepted | node pin (`0xc2`) | `OP_2DUP` reusing a valid-size `0xc2` signature to consume verification weight (weight-budget reuse nuance for §21.9; check commit pin and current status). https://shrincs.review/findings/FND-085055/ |
| `GRV-033441` (null-result record ID; search by ID on `https://shrincs.review`) | null-result | pinned node + bdk-hashcover | Null result explaining domain/hash-type separation between P2MR PQC (`0xc2`, mandatory non-zero hash type) and HashCover (`0xc0`, context `bitcoin/tapscript`). Record ID cited without a guessed direct URL; verify any site URL before linking it. |

## 7. New research questions sent to the shrincs.review crowd

Only **4** genuinely non-duplicate questions (`draft_question` `near_duplicates.duplicate == False` for all four on 2026-12-27) are queued for submission to `shrincs.review`. Their PRs land in `shrincsnet/shrincs.review` (protocol F4 forbids their agents writing anywhere outside `shrincsnet`). Once sent, record the returned question IDs and `https://shrincs.review/questions/` links here and on the matching GitHub Issues, and update issue labels/status as findings merge:

**Q1 — title:** `Do PSBT and wallet signing paths support HashCover SHRINCS on shrincsnet/bitcoin-dev b3f02cbb?`
- `question`: At commit b3f02cbb89d73cabfd69ca3e81c2c145d735eb79 of shrincsnet/bitcoin-dev, does STANDARD_SCRIPT_VERIFY_FLAGS include SCRIPT_VERIFY_CHECKSHRINCS and do wallet PSBT signing, PSBT finalizing and SignTransaction code paths support 48-byte SHRINCS keys with OP_CHECKSHRINCS, resolving the gaps reported as FND-041666 at commit 52785a92?
- `why`: Chapter 21 currently tells readers the secp256k1 curve half can use existing wallet and PSBT tooling; this determines whether wallet PSBT signing actually works on the latest HashCover merge commit.
- `targets`: `["FND-041666"]`. Sent question ID: _pending — fill in after `ask_question` returns_.

**Q2 — title:** `Does DummySignatureChecker implement CheckShrincsSignature on shrincsnet/bitcoin-dev b3f02cbb?`
- `question`: At commit b3f02cbb89d73cabfd69ca3e81c2c145d735eb79 of shrincsnet/bitcoin-dev, does DummySignatureChecker implement CheckShrincsSignature so that script checks that do not supply a transaction signature checker do not fail every OP_CHECKSHRINCS check, resolving FND-040940 reported at commit 52785a92?
- `why`: Determines whether tools that verify scripts without a mempool context (for example unsigned transaction and descriptor checks) reject valid SHRINCS spends on the current branch.
- `targets`: `["FND-040940"]`. Sent question ID: _pending — fill in after `ask_question` returns_.

**Q3 — title:** `Does one-time counter reuse in WOTS+C allow signatures that verify via stateless sl_root?`
- `question`: Under SHRINCS at commit aba7b302fbd97059a52f06c3feb2acde9d3f56e0, if a signer produces two stateful signatures that reuse the same leaf counter for different messages, does the exposed one-time chain information permit producing a valid signature on a new message that verifies via the stateless sl_root path, or is any forgery confined to the reused leaf's stateful path? Settle by tracing fxmss_pubkey_from_sig, WOTS+C chain derivation from sk_seed and the stateless verification root.
- `why`: Chapter 21 motivates the stateless fallback and curve pairings against counter reuse; readers need to know precisely what counter reuse compromises and what it leaves intact.
- `targets`: `["DIG-core-protocol-0102"]`. Sent question ID: _pending — fill in after `ask_question` returns_.

**Q4 — title:** `Pattern A versus sequential hybrid when one component's signing key is compromised`
- `question`: In SHRINCS draft BIP commit aba7b302fbd97059a52f06c3feb2acde9d3f56e0 and HashCover in shrincsnet/bitcoin-dev at commit b3f02cbb89d73cabfd69ca3e81c2c145d735eb79, consider a tapscript of the form curve key OP_CHECKSIGVERIFY then SHRINCS key OP_CHECKSHRINCS and a sequential hybrid construction in which SHRINCS signs m followed by the curve signature: for each construction, can a party holding only the curve secret key (or only the SHRINCS secret key) produce a new valid signature for a different transaction spend? Settle by specifying which secret keys must sign each part of the witness.
- `why`: Chapter 21 contrasts signature-binding on one transaction with spending authorization under key compromise; readers need the exact key requirement stated without ambiguity.
- `targets`: omit (`targets` optional). Sent question ID: _pending — fill in after `ask_question` returns_.

Exact texts above are kept verbatim so contributors know what the crowd has been asked and do not duplicate them. Do not open duplicate `ask.txt` questions about them.

## 8. Verification and PR gates (mandatory before marking an issue ready for review)

1. **Offline specimen verifier (from repo root, Python ≥ 3.11):**
   - `python3 -B scripts/ch21_specimens.py` — must print `ALL CHAPTER 21 SPECIMEN & MODEL CHECKS PASSED` and exit 0. If you add a new specimen number to a table in prose, assert it in `scripts/ch21_specimens.py` (computed from fixtures, never hard-coded without deriving from bytes).
2. **Size model & JS parity:** any new or changed size table value must come from `scripts/ch21_sizes.py` (or `ch21_specimens.py` for real witness measurements, clearly labelled). Check `ch21.html`'s inline JS `ch21Model` still agrees with `ch21_sizes.py` (model functions only — do not edit JS widget logic unless your issue says so).
3. **Inline JS syntax check (for any `ch21.html` PR):** extract `<script>` blocks without `src` and run `node --check` (`node -c`). Remember `<` inside JS strings is fine in `textContent` but if assigned via `innerHTML` placeholders like `<48 B>` vanish as HTML tags — use `‹48 B›` or `&lt;48 B&gt;` per render method (existing Script Lab uses `‹32 B›` — follow that convention).
4. **LaTeX build and PDF verification (for any `.tex` PR — run locally on your machine before PR):**
   - In this repo: `/usr/local/texlive/2024/bin/universal-darwin/pdflatex -interaction=nonstopmode -halt-on-error bitcoin-transactions.tex` **three times** (or standard `pdflatex` if that exact TeX Live 2024 path is not installed on a contributor's OS — state your TeX distribution and version in the PR; never silently skip rebuild of `bitcoin-transactions.pdf`).
   - Check `.log` for new `Overfull \hbox` / `Overfull \vbox` inside Chapter 21 page ranges, `invalid in math mode`, `Missing character` or undefined references. Long hex strings in `\texttt` overflow — wrap hex in fixed-width byte tables (≤16 bytes/row with offset column) or `verbatim`-style wrapped lines. Do not put `\small` inside `\[ … \]` (wrap group outside math). Avoid literal `§` in LaTeX (`Section~` or `\S`).
   - Verify **in the PDF**, not just `.tex`: `pdftotext -layout bitcoin-transactions.pdf - | grep -F '<unique phrase>'` AND render the new/changed pages (`pdftoppm -png -r 120 -f <first> -l <last> bitcoin-transactions.pdf /tmp/ch21p`) and inspect them visually, **including box titles** (`pdftotext` does not extract small-caps `tcolorbox` titles).
   - Commit rebuilt `bitcoin-transactions.pdf` in the same PR as `.tex` changes (`fix_files` / PR body lists both `.tex` and `.pdf`). If a contributor environment cannot run LaTeX, mark PR clearly `PDF rebuild pending` in draft state — do not present unbuilt `.tex` edits as complete.
5. **Parity check for Chapter 21 (direct):** compare sorted list of `ch21.html` `<h2>`/`<h3>` normalized titles with LaTeX `\section{}`/`\subsection{}` titles between `\chapter{SHRINCS with secp256k1 and P-521}` and `\chapter{…Appendix A…}` (or chapter end). Counts and normalized titles must match 1:1. Also check tables' rows/numbers and any figure node labels/arrows match structurally across formats (skill figure-parity rule: TikZ and HTML/SVG diagrams must have identical nodes, labels and arrows — `tabular` tables are fine for byte layouts and count as matching tables).
6. **Prose, house style and titles:**
   - Use existing `style.css` box classes only: `box insight`, `box warning`, `box history`, `box hexbox`, `box parsebox` (LaTeX equivalents per skill table; check preamble of `bitcoin-transactions.tex` for exact box environment names before using `historybox` in `.tex` — copy how other chapters write them).
   - Never title a box "From the Codebase" unless quoting an actual named external codebase; for our regtest examples use truthful titles such as `Regtest Specimen` or `From the Regtest Run`.
   - Explanatory sentences must have concrete referents on the page (no "that square"-style dangling references); forward references to later chapters are not needed (Chapter 21 is the last chapter); backward cross-references must use current chapter numbers (Chapter 21 of 21 — `Chapter 21` in other chapters refers to this chapter; check `Chapter~21` only if renumbering chapters, which we are NOT doing).
   - Append-only exercise IDs listed in §4 — keep every existing solution `<p><strong>L1.</strong>` matched 1:1 to its question.
7. **Git identity and scope (for contributors and local agents):**
   - Do not commit `__pycache__/`, `.DS_Store`, `.vercel/`, `.aux/.log` or temporary render PNGs. Stage explicit file paths, never `git add -A` blindly in the root checkout.
   - Branch from current `main` (after foundation PR merges for section PRs). Keep PRs focused on one issue; reference the issue number in title/body; paste the exact verifier/test commands run and their raw pass output in the PR body. Deploy (`vercel --prod`) is performed **only by the maintainer after merge**, never by external PR authors.

## 9. Maintainer-only close-out steps (Brian's checkout)

- Local issue tracker lives in `~/Claude/txbook/issue_tracker/` (port 8766). Log `ch21` issues/edits in real time in Brian's local tracker when applying maintainer changes locally; external contributors do not need to touch `issue_tracker/` (do not commit modified `issue_tracker/data/*.json` in external content PRs — those are maintainer state).
- After merge of dual-format PRs: maintainer verifies local HTML preview and rendered PDF pages side-by-side with Ch. 12/13 aesthetic standard, then deploys from `/Users/brianhirschfield/Claude/txbook` (`pwd` check) with `vercel --prod --yes` and curl-verifies `https://txbook.magicinternetmath.com/ch21.html` for the new content before closing tracker entries as `fixed`/`verified`.

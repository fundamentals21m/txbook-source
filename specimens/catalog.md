# Transaction Specimens Catalog

## Collected 2026-03-20

### 1. Satoshi → Hal Finney (Block 170) — P2PK
- **txid:** f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16
- **Type:** P2PK (1 input, 2 outputs)
- **Block:** 170 (Jan 12, 2009)
- **Amount:** 10 BTC to Hal, 40 BTC change back to Satoshi
- **Fee:** 0
- **Size:** 275 bytes
- **Use:** Chapter 1 (Transaction Anatomy) + Chapter 2 (P2PK)

### 2. P2WPKH Consolidation (Mempool)
- **txid:** b452c1fcaae833fd16e619f2638836936b2f923d2b110602538f001b1c542013
- **Type:** P2WPKH (3 inputs, 1 output)
- **Size:** 488 bytes, Weight: 980
- **Use:** Chapter on P2WPKH

### 3. P2WPKH → P2PKH (Mempool)
- **txid:** fa61c0e88f61bae5644c1c2e69446b0b4a7d555ebb2e1a84e9c921aad0ce4a3e
- **Type:** P2WPKH inputs, P2PKH output
- **Size:** 343 bytes, Weight: 721
- **Use:** Chapter on P2PKH + cross-type transactions

### 4. Runes Transaction (Mempool)
- **txid:** 0e109e58a7f837a3c5298e858a614e4deed6130faf872211559a7a855c6e06e9
- **Type:** P2WPKH + OP_RETURN with OP_PUSHNUM_13 (Runes tag)
- **Size:** 222 bytes, Weight: 558
- **Use:** Runes chapter

### 5. Coinbase (Block 941495, AntPool)
- **txid:** d74c6e04d802719e196d69b71d7db8c75d8b010e273162cdf1a5d834beb4d45b
- **Type:** Coinbase with multiple OP_RETURN outputs
- **Size:** 471 bytes, Weight: 1776
- **Use:** Coinbase chapter

### 6. P2WSH 2-of-3 Multisig (Block 941495)
- **txid:** 683020d1f6a2615ef6b2a78bc6c0d2eb4148329d7d2bdcc64253840b5590fea8
- **Type:** P2WSH multisig (2-of-3)
- **Size:** 478 bytes, Weight: 1147
- **Use:** P2WSH / Multisig chapter

### 7. Block 100,000 P2PKH (first non-coinbase tx) — P2PKH
- **txid:** fff2525b8931402dd09222c50775608f75787bd2b87e56995a7bdd30f79702c4
- **Type:** P2PKH (1 input, 2 outputs)
- **Block:** 100,000 (Dec 29, 2010)
- **Amount:** 50 BTC → 5.56 BTC + 44.44 BTC change
- **Fee:** 0
- **Size:** 259 bytes
- **Use:** Chapter 5 (P2PKH)

### 8. Block 450,000 P2SH 2-of-3 Multisig — P2SH
- **txid:** 521f7c6781ced91da6cc8eb4c64b283d2e99f98627daf8a3a0c60432d8e8f601
- **Type:** P2SH 2-of-3 multisig (1 input, 2 outputs)
- **Block:** 450,000 (Jan 25, 2017)
- **Amount:** 0.25605948 BTC → 0.245 + 0.01043948 BTC
- **Fee:** 62,000 sats
- **Size:** 370 bytes
- **Use:** Chapter 6 (P2SH)

### 9. Block 481,824 First SegWit Transaction — P2SH-P2WPKH
- **txid:** 8f907925d2ebe48765103e6845c06f1f2bb77c6adc1cc002865865eb5cfd5c1c
- **Type:** P2SH-P2WPKH (1 input, 2 outputs: P2SH + OP_RETURN)
- **Block:** 481,824 (August 24, 2017 — SegWit activation block)
- **Amount:** 500,000 sats → 311,000 sats + OP_RETURN ("BIP141 \o/ Hello SegWit...")
- **Fee:** 189,000 sats (~859 sat/vbyte)
- **Size:** 302 bytes, Weight: 878 WU, vsize: 220 vbytes
- **Witness:** 72-byte DER sig + 33-byte compressed pubkey
- **Use:** Chapter 8 (Segregated Witness)

### 10. Block 600,000 P2WPKH — Native SegWit v0
- **txid:** cafee3cf4697040c35ec0f3bd3778e47c569bd4afbdc81f179be9333a1c67afb
- **Type:** P2WPKH (1 input, 2 P2WPKH outputs)
- **Block:** 600,000 (October 19, 2019 — milestone block, mined by Bitfury)
- **Amount:** 100,000 sats → 64,680 + 24,820 sats
- **Fee:** 10,500 sats (74.5 sat/vbyte)
- **Size:** 222 bytes, Weight: 561 WU, vsize: 141 vbytes
- **Witness:** 71-byte DER sig (r=32, s=32, no padding) + 33-byte compressed pubkey = 107 bytes
- **Input address:** bc1qdg63zvel9zrc0jk4n4ajzvum9j2sj3fqzpj8um
- **Hash160(pubkey) = 6a3511333f288787cad59d7b21339b2c95094520** (verified)
- **Use:** Chapter 9 (P2WPKH)

### 11. Block 709,635 P2TR Key Path Spend — First Taproot Spend
- **txid:** 33e794d097969002ee05d336686fc03c9e15a597c1b9827669460fac98799036
- **Type:** P2TR key path spend (1 input, 2 outputs: OP_RETURN + P2TR change)
- **Block:** 709,635 (November 14, 2021 05:40 UTC — 3 blocks after Taproot activation)
- **Input:** 88,480 sats from bc1pxwww0ct9ue7e8tdnlmug5m2tamfn7q06sahstg39ys4c9f3340qqxrdu9k
- **Output 0:** OP_RETURN "I like Schnorr sigs and I cannot lie. @bitbug42"
- **Output 1:** 67,230 sats to bc1p5d7rjq7g6rdk2yhzks9smlaqtedr4dekq08ge8ztwac72sfr9rusxg3297
- **Fee:** 21,250 sats (125.7 sat/vbyte)
- **Size:** 220 bytes, Weight: 676 WU, vsize: 169 vbytes
- **Witness:** Single 64-byte Schnorr signature (key path, no SIGHASH suffix = default)
- **Schnorr sig R.x:** a60c383f71bac0ec919b1d7dbc3eb72dd56e7aa99583615564f9f99b8ae4e837
- **Schnorr sig s:** b758773a5b2e4c51348854c8389f008e05029db7f464a5ff2e01d5e6e626174a
- **Input x-only key:** 339ce7e165e67d93adb3fef88a6d4beed33f01fa876f05a225242b82a631abc0
- **Locktime:** 709,631 (anti-fee-sniping)
- **Sequence:** 0xfffffffd (RBF signaling)
- **Use:** Chapter 12 (Taproot P2TR)

### 12. Block 709,635 P2TR Script Path Spend — First Script Path
- **txid:** 37777defed8717c581b4c0509329550e344bdc14ac38f71fc050096887e535c8
- **Type:** P2TR (2 inputs: key path + script path, 1 P2WPKH output)
- **Block:** 709,635 (November 14, 2021 — same block as specimen #11)
- **Input 0:** 491,750 sats (key path, bc1ptapr00ta4etkkd9tez5ud7j0pe...)
- **Input 1:** 491,750 sats (script path, bc1ptapr00tlj0rfgqarp34kg8e8en6...)
- **Output:** 965,300 sats to bc1qzulaxy8fmvk8a92sec8s8u0xcqwcxw4fx037d8 (P2WPKH)
- **Fee:** 18,200 sats (100.0 sat/vB)
- **Size:** 358 bytes, Weight: 727 WU, vsize: 182 vbytes
- **TapScript:** `<pubkey> OP_CHECKSIG` (34 bytes)
- **Control block:** 65 bytes (leaf version 0xc0 + internal key + 1 Merkle sibling)
- **Internal key:** d9dfdf0fe3c83e9870095d67fff59a8056dad28c6dfb944bb71cf64b90ace9a7
- **Merkle sibling:** 776b22a1185fb2dc9524f6b178e2693189bf01655d7f38f043923668dc5af45b
- **TapLeaf hash:** 36471a88c27bfabaf3f6ffd384fc79816b595d2348f50f82a08b4dde15f2933e
- **Merkle root:** fc547ac3bb0bc2d6bfd4c647e8342ad62ed89a15b005ccc2dde9efc4cb8573f0
- **TapTweak:** cba3d466138a3e99b46db0de59356ee2aedbcaa8b38620984e0d02053153b335
- **Output key Q:** 5f4237bd7f93c69403a30c6b641f27ccf5201090152fcf1596474221307831c3 (verified: Q = P + tG)
- **Vanity addresses:** Both inputs start with bc1ptapr00t ("taproot")
- **Use:** Chapter 13 (Tapscript / Script Path)

### 13. Block 840,000 Coinbase — 4th Halving Block
- **txid:** a0db149ace545beabbd87a8d6b20ffd6aa3b5a50e58add49a3d435f898c272cf
- **Type:** Coinbase (1 null input, 3 outputs: P2PKH reward + 2 OP_RETURNs)
- **Block:** 840,000 (April 20, 2024 00:09 UTC — 4th halving)
- **Miner:** ViaBTC ("/ViaBTC/Mined by buzz120/")
- **Size:** 316 bytes, Weight: 1156 WU, vsize: 289 vB
- **Subsidy:** 3.125 BTC (first block at 4th halving rate)
- **Fees:** 37.626 BTC (Runes launch frenzy — 12× subsidy!)
- **Total reward:** 40.751 BTC
- **ScriptSig:** 96 bytes: BIP 34 height (03 40d10c) + "/ViaBTC/Mined by buzz120/" + RSK merge-mining data + extra nonce
- **Output 0:** P2PKH 40.751 BTC → 18cBEMRxXHqzWWCxZNtU91F5sbUNKhL5PX
- **Output 1:** OP_RETURN RSKBLOCK (RSK merge-mining commitment)
- **Output 2:** OP_RETURN aa21a9ed... (SegWit witness commitment)
- **Witness:** 32-byte all-zeros nonce (coinbase witness commitment nonce)
- **Use:** Chapter 14 (The Coinbase Transaction)

### 14. Block 308,570 OP_RETURN — "charley loves heidi"
- **txid:** 8bae12b5f4c088d940733dcd1455efc6a3a69cf9340e17a981286d3778615684
- **Type:** P2PKH + OP_RETURN (1 input, 2 outputs)
- **Block:** 308,570 (June 30, 2014)
- **OP_RETURN data:** "charley loves heidi" (19 bytes ASCII)
- **Input:** 220,000 sats from P2PKH (uncompressed key, 65 bytes)
- **Output 0:** OP_RETURN 0 sats (21-byte scriptPubKey)
- **Output 1:** P2PKH change 200,000 sats
- **Fee:** 20,000 sats (78.7 sat/byte)
- **Size:** 254 bytes, Weight: 1,016 WU (all non-witness)
- **Use:** Chapter 15 (OP_RETURN)

### 18. Block 207,733 First SIGHASH_ALL|ANYONECANPAY — Assurance Contract
- **txid:** `51bf528ecf3c161e7c021224197dbe84f9a8564212f6207baa014c01a1668e1e`
- **Block:** 207,733 (November 13, 2012)
- **Type:** P2PKH, 2 inputs both signed with 0x81, 1 output
- **Input 0:** 200,000 sats from 1D9vyXBt34tbmyDkdkoonMh65jQaijuW87 (compressed key)
- **Input 1:** 200,000 sats from 137Co4PhcbsiEvybQuNGF2KYd1ZHKtNwys (compressed key)
- **Output 0:** 300,000 sats to 19PphSFfxzmsSZ3JiRacQArEgN1b67ar83 (P2PKH)
- **Fee:** 100,000 sats (293 sat/byte)
- **Size:** 341 bytes, Weight: 1,364 WU
- **Key detail:** Earliest confirmed 0x81 transaction on mainnet. Two different signers pooling into one output — a real assurance contract, 5 months after Gregory Maxwell's BitcoinTalk proposal.
- **Found via:** BigQuery scan of sighash bytes across first 400,000 blocks
- **Use:** Chapter 3 (SIGHASH Flags — ANYONECANPAY example)

## Still Need
- [x] ~~P2PKH → P2PKH (classic legacy)~~ → Block 100,000 tx
- [x] ~~P2TR key path spend~~ → Block 709,635 (specimen #11)
- [x] ~~P2TR script path spend~~ → Block 709,635 (specimen #12)
- [x] ~~Coinbase~~ → Block 840,000 (specimen #13)
- [x] ~~OP_RETURN~~ → Block 308,570 (specimen #14)
- [ ] P2SH-P2WPKH (wrapped SegWit)
- [ ] Timelock (CLTV or CSV)
- [ ] Lightning channel open/close
- [x] ~~Ordinals inscription~~ → Inscription #0, Block 767,430 (commit: 274bda66..., reveal: 6fb976ab...)
- [x] ~~Runes etching~~ → Block 840,000 tx index 1 (2bb85f4b...)
- [ ] Batch transaction (many outputs)

### 17. Rune Etching (Block 840,000)
- **txid:** `2bb85f4b004be6da54f766c17c1e855187327112c231ef2ff35ebad0ea67c69e`
- **Block:** 840,000 (April 20, 2024 00:09 UTC)
- **Rune ID:** 840000:1
- **Input:** 1 (P2TR, 2,471,128,002 sats)
- **Output 0:** P2TR, 1,797,928,002 sats
- **Output 1:** OP_RETURN (runestone), 0 sats
- **Runestone:** OP_RETURN OP_13 + 33-byte payload
- **Fields:** Flags=7 (Etch+Terms+Turbo), Symbol=U+16A0 (ᚠ), Div=2, Premine=11B, Cap=1,111,111, Amount=100
- **Fee:** 673,200,000 sats (6.732 BTC, ~3.6M sat/vB)
- **Size:** 330 B, Weight: 747 WU, vsize: 187 vB
- **Also contains:** Inscription (ord envelope in witness)
- **Use:** Chapter 20 (Runes)

### 15. Inscription #0 — Commit Transaction (Block 767,430)
- **txid:** `274bda6667e60bedede0d87f351220da4089427e6122f7d0bbd8e662b3796358`
- **Block:** 767,430 (December 14, 2022 20:32 UTC)
- **Input:** 1 (P2WPKH, 111,794 sats)
- **Output 0:** P2TR, 10,000 sats (inscription commit)
- **Output 1:** P2WPKH, 101,531 sats (change)
- **Fee:** 263 sats
- **Size:** 234 B, Weight: 609 WU, vsize: 153 vB
- **Use:** Chapter 19 (Ordinals — commit phase)

### 16. Inscription #0 — Reveal Transaction (Block 767,430)
- **txid:** `6fb976ab49dcec017f1e201e84395983204ae1a7c2abf7ced0a85d692e442799`
- **Block:** 767,430 (December 14, 2022 20:32 UTC)
- **Input:** 1 (spends commit P2TR output, script-path)
- **Output:** 1 (P2WPKH, 9,678 sats)
- **Fee:** 322 sats (~1 sat/vB)
- **Size:** 1,040 B, Weight: 1,286 WU, vsize: 322 vB
- **Witness:** Schnorr sig (64B) + tapscript w/ envelope (~856B) + control block (33B)
- **Content:** 100×100 PNG skull ("image/png"), split across 2 OP_PUSHDATA2 pushes
- **Stripped size:** 82 B (92% witness)
- **Use:** Chapter 19 (Ordinals — reveal phase, primary specimen)

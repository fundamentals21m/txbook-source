# Citation Pass — Footnote Convention

## Style
- First mention of a BIP in each chapter: `\footnote{BIP~NNN, ``Title,'' \url{https://github.com/bitcoin/bips/blob/master/bip-NNNN.mediawiki}.}`
- Subsequent mentions in same chapter: no footnote (BIP number alone suffices)
- Blockchain specimens: `\footnote{Viewable at \url{https://mempool.space/tx/TXID}.}`
- Historical claims (dates, events): footnote with source
- Satoshi whitepaper: `\footnote{S.~Nakamoto, ``Bitcoin: A Peer-to-Peer Electronic Cash System,'' 2008, \url{https://bitcoin.org/bitcoin.pdf}.}`
- Bitcoin Core releases: `\footnote{Bitcoin Core v0.X.0 release notes, \url{https://bitcoin.org/en/release/vX.X.X}.}`

## BIP URL Pattern
`https://github.com/bitcoin/bips/blob/master/bip-NNNN.mediawiki`

## Progress Tracking
- [x] Chapter 1: The Raw Transaction (12 footnotes)
- [x] Chapter 2: The Script Machine (5 footnotes: BIP 147, BIP 347, BIP 141, CVE-2010-5139, DAO hack)
- [x] Chapter 3: Hashing and Signing (13 footnotes: Diffie-Hellman, FIPS 180-2, ANSI X9.62, RFC 6979, Android SecureRandom, BIP 66, BIP 62/141, BIP 143, BIP 340, Mt. Gox, Maxwell assurance contract, Hearn Lighthouse, Hearn departure post, Flipstarter, specimen 0x81 txid+BigQuery)
- [x] Chapter 4: Pay to Public Key (5 footnotes: BIP 34, Patoshi/Lerner, Bitcoin Core 0.6.0, 0.8.0, Roetteler quantum)
- [x] Chapter 5: Pay to Public Key Hash (4 footnotes: Block 100k, specimen txid, Block 728 first P2PKH, RIPEMD-160)
- [x] Chapter 6: Pay to Script Hash (5 footnotes: BIP 16, BIP 12, BIP 17, specimen txid, BIP 13)
- [x] Chapter 7: Multisig (3 footnotes: BIP 147, BIP 11, BIP 67)
- [x] Chapter 8: Segregated Witness (3 footnotes: BIP 141/143/144, specimen txid, BIP 341)
- [x] Chapter 9: P2WPKH (3 footnotes: specimen txid, BIP 173, BIP 350)
- [x] Chapter 10: P2WSH (1 footnote: specimen txid)
- [x] Chapter 11: Wrapped SegWit (3 footnotes: BIP 141, Bitcoin Core 0.16.0, 0.20.0)

- [x] Chapter 12: Taproot P2TR (7 footnotes: Block 709,632 timestamp, BIP 340/341/342 grouped, specimen txid, BIP 141, BIP 173, BIP 143, BIP 350)
- [x] Chapter 13: Tapscript (6 footnotes: specimen txid, BIP 341, BIP 342, OP_CHECKSIGADD/BIP 342, BIP 340, BIP 143)
- [x] Chapter 14: The Coinbase (3 footnotes: specimen txid, BIP 34, BIP 141 witness commitment)
- [x] Chapter 15: OP_RETURN (2 footnotes: specimen txid, MAX_OP_RETURN_RELAY policy reference)

- [x] Chapter 16: Timelocks (4 footnotes: BIP 113, BIP 65, BIP 68, BIP 112)

- [x] Chapter 17: RBF & CPFP (5 footnotes: BIP 125, Core 0.12.0, Core 24.0, Core 28.0/PR#30493, BIP 431)

- [x] Chapter 18: Lightning Network (1 footnote: BOLT 3)
- [x] Chapter 19: Ordinals and Inscriptions (3 footnotes: Ordinals BIP, commit tx mempool, reveal tx mempool)
- [x] Chapter 20: Runes (2 footnotes: Runes docs/ord, specimen tx mempool)

## Totals
- 86 footnotes across 20 chapters
- 0 errors, 0 overfull hboxes after URL break fix
- `\usepackage[hyphens]{url}` + `\def\UrlBreaks{...}` added to preamble for long URL line breaking

## Additional Fix
- Added `\usepackage[hyphens]{url}` before `\usepackage{hyperref}` and `\def\UrlBreaks` to allow line breaks at any alphanumeric character in URLs (fixes 7 overfull hboxes from long mempool.space txid URLs in footnotes)

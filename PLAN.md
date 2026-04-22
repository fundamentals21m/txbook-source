# The Bitcoin Transaction Book
## "Every Byte Tells a Story: A Complete Guide to Bitcoin Transaction Anatomy"

### Concept
A visual, byte-by-byte guide to every type of Bitcoin transaction. Each chapter takes a real transaction from the blockchain or mempool, displays its raw hex, and parses every single byte with color-coded annotations, TikZ structure diagrams, and Script execution traces.

### Target Audience
Developers, protocol engineers, and technically curious Bitcoiners who want to understand exactly what's happening at the wire level.

### Format
- LaTeX PDF (same production quality as Quantum Threat)
- Color-coded hex displays using custom LaTeX environments
- TikZ diagrams for transaction structure, Script stack execution
- Real specimens from the blockchain (permanent, verifiable)

---

### Chapter Outline

#### Part I: Foundations
1. **The Raw Transaction** — What every byte means
   - Specimen: Satoshi → Hal Finney (block 170, txid f4184fc5...)
   - Version, varint encoding, little-endian, inputs, outputs, locktime
   - The complete 275-byte transaction parsed byte by byte
   
2. **The Script Machine** — Bitcoin's stack-based VM
   - OP_codes, the evaluation stack, Script semantics
   - scriptPubKey vs scriptSig: the lock and the key
   - Execution trace of P2PK (using the Hal Finney tx)
   - Why Satoshi chose a stack machine

3. **Hashing and Signing** — How txids and signatures work
   - Double SHA-256 for txids
   - DER-encoded ECDSA signatures
   - SIGHASH flags (ALL, NONE, SINGLE, ANYONECANPAY)
   - The serialization that gets signed vs what gets broadcast

#### Part II: The Classic Era (2009–2017)
4. **P2PK** — Pay to Public Key
   - The original output type (Satoshi's choice)
   - Why it exposes the public key (quantum implications)
   - Coinbase outputs in early blocks

5. **P2PKH** — Pay to Public Key Hash
   - The "1-address" revolution
   - OP_DUP OP_HASH160 ... OP_EQUALVERIFY OP_CHECKSIG
   - Full script execution trace with stack diagrams
   - Why hashing the pubkey adds a security layer

6. **P2SH** — Pay to Script Hash (BIP 16)
   - The "3-address" era
   - Redeem scripts, the two-phase evaluation model
   - P2SH multisig (2-of-3)
   - Why P2SH was controversial

7. **Multisig** — Multiple signatures
   - Bare multisig (OP_CHECKMULTISIG)
   - The off-by-one bug (dummy OP_0)
   - P2SH-wrapped multisig
   - m-of-n combinations

#### Part III: The SegWit Revolution (2017–2021)
8. **Segregated Witness** — The witness field
   - The malleability problem that motivated SegWit
   - Marker byte (0x00) and flag byte (0x01)
   - Witness data structure
   - Weight vs size vs vsize
   - BIP 141/143/144

9. **P2WPKH** — Native SegWit v0
   - The "bc1q" address
   - Empty scriptSig, witness with [sig, pubkey]
   - Bech32 encoding
   - Fee savings vs P2PKH

10. **P2WSH** — SegWit Script Hash
    - Witness scripts
    - P2WSH multisig
    - The witness stack

11. **P2SH-P2WPKH** — Wrapped SegWit
    - Backward compatibility bridge
    - The "3-address that's really SegWit" pattern
    - Why this exists and when to use it

#### Part IV: The Taproot Era (2021–present)
12. **Taproot** — P2TR and Schnorr Signatures
    - BIP 340/341/342
    - Schnorr signatures (64 bytes, no DER encoding)
    - x-only public keys (32 bytes)
    - Key path spending
    - The "bc1p" address

13. **Tapscript** — P2TR Script Path
    - The Merkle tree of scripts
    - Control block structure
    - TapLeaf and TapBranch
    - Script path execution trace

#### Part V: Special Transactions
14. **The Coinbase** — Block rewards
    - The null input (all zeros txid, 0xFFFFFFFF vout)
    - Arbitrary data in scriptSig (block height BIP 34)
    - Witness commitment (SegWit coinbase)
    - Mining pool tags

15. **OP_RETURN** — Data embedding
    - Provably unspendable outputs
    - 80-byte data limit
    - Protocols built on OP_RETURN

16. **Timelocks** — Time-locked transactions
    - nLockTime (absolute, tx-level)
    - OP_CHECKLOCKTIMEVERIFY (absolute, script-level)
    - nSequence and OP_CHECKSEQUENCEVERIFY (relative)
    - The dual interpretation of locktime values

17. **RBF and CPFP** — Fee management
    - Replace-by-fee signaling (nSequence < 0xFFFFFFFE)
    - Child-pays-for-parent mechanics
    - Full RBF vs opt-in RBF
    - Package relay

#### Part VI: Protocol Layer Transactions
18. **Lightning Network** — Payment channels
    - Funding transaction (2-of-2 multisig)
    - Commitment transactions (asymmetric)
    - HTLC outputs
    - Cooperative close vs force close
    - Penalty transactions

19. **Ordinals and Inscriptions** — NFTs on Bitcoin
    - The envelope protocol (OP_FALSE OP_IF ... OP_ENDIF)
    - Content type and data embedding
    - Inscription reveal transaction
    - Sat numbering and transfer

20. **Runes** — Fungible tokens
    - The Runes protocol (OP_RETURN + OP_PUSHNUM_13)
    - Etching, minting, and transfer
    - Runestone structure

#### Appendix
A. **Complete OP_Code Reference** — Every opcode with hex value and description
B. **Transaction Size Calculator** — Formulas for estimating vsize
C. **Hex Parsing Cheat Sheet** — Quick reference for field offsets

---

### Production Notes
- Compile: `/usr/local/texlive/2024/bin/universal-darwin/pdflatex`
- Same preamble conventions as Quantum Threat (mathpazo, beramono, tcolorbox)
- Custom environments for hex display, script execution, byte annotation
- All specimens verifiable via mempool.space or any block explorer

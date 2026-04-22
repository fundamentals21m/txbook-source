/**
 * Inline Interactive Hex Specimen
 * 
 * Usage: place a <div class="specimen-hex" data-specimen="block170"></div>
 * anywhere in a chapter page, include this script, and the hex becomes
 * hoverable with field-level highlighting and explanations.
 */

const SPECIMENS = {
  block170: {
    title: "Block 170 — Satoshi → Hal Finney (275 bytes)",
    link: "https://mempool.space/tx/f4184fc596403b9d638783cf57adfe4c75c605f6356fbc91338530e9831e9e16",
    hex: "0100000001c997a5e56e104102fa209c6a852dd90660a20b2d9c352423edce25857fcd370400000000484730440220 4e45e16932b8af514961a1d3a1a25fdf3f4f7732e9d624c6c61548ab5fb8cd410220181522ec8eca07de4860a4acdd12909d831cc56cbbac4622082221a8768d1d09 01ffffffff0200ca9a3b00000000434104ae1a62fe09c5f51b13905f07f06b99a2f7159b2225f374cd378d71302fa28414e7aab37397f554a7df5f142c21c1b7303b8a0626f1baded5c72a704f7e6cd84cac00286bee00000000434104 11db93e1dcdb8a016b49840f8c53bc1eb68a382e97b1482ecad7b148a6909a5cb2e0eaddfb84ccf9744464f82e160bfa9b8b64f9d4c03f999b8643f656b412a3ac00000000",
    fields: [
      {s:0,l:4,c:"version",n:"Version",d:"Version 1 (little-endian: 01 00 00 00 = 1)"},
      {s:4,l:1,c:"varint",n:"Input count",d:"1 input"},
      {s:5,l:32,c:"txid",n:"Previous transaction hash",d:"Block 9 coinbase txid (internal byte order — reverse for display)"},
      {s:37,l:4,c:"vout",n:"Previous output index",d:"Output index 0 (little-endian)"},
      {s:41,l:1,c:"varint",n:"ScriptSig length",d:"72 bytes (0x48)"},
      {s:42,l:71,c:"scriptsig",n:"DER signature",d:"ECDSA signature (r, s) over the transaction sighash"},
      {s:113,l:1,c:"sighash",n:"SIGHASH byte",d:"0x01 = SIGHASH_ALL — signs all inputs and all outputs"},
      {s:114,l:4,c:"seq",n:"Sequence number",d:"0xFFFFFFFF — final (no RBF, no relative timelock)"},
      {s:118,l:1,c:"varint",n:"Output count",d:"2 outputs"},
      {s:119,l:8,c:"value",n:"Output 0 value",d:"1,000,000,000 satoshis = 10 BTC (to Hal Finney)"},
      {s:127,l:1,c:"varint",n:"ScriptPubKey 0 length",d:"67 bytes (0x43)"},
      {s:128,l:67,c:"spk",n:"ScriptPubKey 0 (P2PK)",d:"Hal Finney's uncompressed public key (65 bytes) + OP_CHECKSIG"},
      {s:195,l:8,c:"value",n:"Output 1 value",d:"4,000,000,000 satoshis = 40 BTC (change back to Satoshi)"},
      {s:203,l:1,c:"varint",n:"ScriptPubKey 1 length",d:"67 bytes (0x43)"},
      {s:204,l:67,c:"spk",n:"ScriptPubKey 1 (P2PK)",d:"Satoshi's uncompressed public key + OP_CHECKSIG"},
      {s:271,l:4,c:"locktime",n:"Locktime",d:"0 — no lock, transaction valid immediately"},
    ]
  },
  anyonecanpay: {
    title: "Block 207,733 — First ANYONECANPAY (341 bytes)",
    link: "https://mempool.space/tx/51bf528ecf3c161e7c021224197dbe84f9a8564212f6207baa014c01a1668e1e",
    hex: "0100000002f6044c0ad485f633b41f97d0d793eb2837ae40f738ff6d5f50fdfd10528c1d76010000006b48304502205853c7f1395785bfabb03c57e962eb076ff24d8e4e573b04db13b45ed3ed6ee20221009dc82ae43be9d4b1fe2847754e1d36dad48ba801817d485dc529afc516c2ddb481210305584980367b321fad7f1c1f4d5d723d0ac80c1d80c8ba12343965b48364537affffffff9c6af0df6669bcded19e317e25bebc8c78e48df8ae1fe02a7f030818e71ecd40010000006c4930460221008269c9d7ba0a7e730dd16f4082d29e3684fb7463ba064fd093afc170ad6e0388022100bc6d76373916a3ff6ee41b2c752001fda3c9e048bcff0d81d05b39ff0f4217b2812103aae303d825421545c5bc7ccd5ac87dd5add3bcc3a432ba7aa2f2661699f9f659ffffffff01e0930400000000001976a9145c11f917883b927eef77dc57707aeb853f6d389488ac00000000",
    fields: [
      {s:0,l:4,c:"version",n:"Version",d:"Version 1"},
      {s:4,l:1,c:"varint",n:"Input count",d:"2 inputs — two different pledgers"},
      {s:5,l:32,c:"txid",n:"Input 0 prev txid",d:"Pledger A's UTXO (200,000 sats)"},
      {s:37,l:4,c:"vout",n:"Input 0 prev vout",d:"Output index 1"},
      {s:41,l:1,c:"varint",n:"Input 0 scriptSig length",d:"107 bytes"},
      {s:42,l:71,c:"scriptsig",n:"Input 0 DER signature",d:"Pledger A's ECDSA signature"},
      {s:113,l:1,c:"sighash",n:"Input 0 SIGHASH byte",d:"0x81 = ALL|ANYONECANPAY — locks outputs, allows other inputs"},
      {s:114,l:1,c:"scriptsig",n:"Input 0 pubkey push",d:"33 bytes (0x21) — compressed pubkey follows"},
      {s:115,l:33,c:"scriptsig",n:"Input 0 public key",d:"Pledger A's compressed public key (different from Pledger B)"},
      {s:148,l:4,c:"seq",n:"Input 0 sequence",d:"0xFFFFFFFF"},
      {s:152,l:32,c:"txid",n:"Input 1 prev txid",d:"Pledger B's UTXO (200,000 sats)"},
      {s:184,l:4,c:"vout",n:"Input 1 prev vout",d:"Output index 1"},
      {s:188,l:1,c:"varint",n:"Input 1 scriptSig length",d:"108 bytes"},
      {s:189,l:72,c:"scriptsig",n:"Input 1 DER signature",d:"Pledger B's ECDSA signature"},
      {s:261,l:1,c:"sighash",n:"Input 1 SIGHASH byte",d:"0x81 = ALL|ANYONECANPAY — same flag, independent signer"},
      {s:262,l:1,c:"scriptsig",n:"Input 1 pubkey push",d:"33 bytes (0x21)"},
      {s:263,l:33,c:"scriptsig",n:"Input 1 public key",d:"Pledger B's compressed public key"},
      {s:296,l:4,c:"seq",n:"Input 1 sequence",d:"0xFFFFFFFF"},
      {s:300,l:1,c:"varint",n:"Output count",d:"1 output — the shared funding goal"},
      {s:301,l:8,c:"value",n:"Output value",d:"300,000 satoshis (0.003 BTC) — the assurance contract target"},
      {s:309,l:1,c:"varint",n:"ScriptPubKey length",d:"25 bytes"},
      {s:310,l:25,c:"spk",n:"ScriptPubKey (P2PKH)",d:"OP_DUP OP_HASH160 <hash160> OP_EQUALVERIFY OP_CHECKSIG → address 19PphS...r83"},
      {s:335,l:4,c:"locktime",n:"Locktime",d:"0 — no lock"},
    ]
  },
  p2pkh_100k: {
    title: "Block 100,000 — P2PKH (259 bytes)",
    link: "https://mempool.space/tx/fff2525b8931402dd09222c50775608f75787bd2b87e56995a7bdd30f79702c4",
    hex: "0100000001032e38e9c0a84c6046d687d10556dcacc41d275ec55fc00779ac88fdf357a187000000008c493046022100c352d3dd993a981beba4a63ad15c209275ca9470abfcd57da93b58e4eb5dce82022100840792bc1f456062819f15d33ee7055cf7b5ee1af1ebcc6028d9cdb1c3af7748014104f46db5e9d61a9dc27b8d64ad23e7383a4e6ca164593c2527c038c0857eb67ee8e825dca65046b82c9331586c82e0fd1f633f25f87c161bc6f8a630121df2b3d3ffffffff0200e32321000000001976a914c398efa9c392ba6013c5e04ee729755ef7f58b3288ac000fe208010000001976a914948c765a6914d43f2a7ac177da2c2f6b52de3d7c88ac00000000",
    fields: [
      {
            "s": 0,
            "l": 4,
            "c": "version",
            "n": "Version",
            "d": "Version 1"
      },
      {
            "s": 4,
            "l": 1,
            "c": "varint",
            "n": "Input count",
            "d": "1 input"
      },
      {
            "s": 5,
            "l": 32,
            "c": "txid",
            "n": "Input 0 prev txid",
            "d": "87a157f3fd88ac7907c0..."
      },
      {
            "s": 37,
            "l": 4,
            "c": "vout",
            "n": "Input 0 prev vout",
            "d": "Output index 0"
      },
      {
            "s": 41,
            "l": 1,
            "c": "varint",
            "n": "Input 0 scriptSig length",
            "d": "140 bytes"
      },
      {
            "s": 42,
            "l": 73,
            "c": "scriptsig",
            "n": "Input 0 DER signature",
            "d": "73-byte ECDSA signature (r, s components)"
      },
      {
            "s": 115,
            "l": 1,
            "c": "sighash",
            "n": "Input 0 sighash",
            "d": "0x01 = SIGHASH_ALL"
      },
      {
            "s": 116,
            "l": 1,
            "c": "varint",
            "n": "Input 0 pubkey push",
            "d": "65 bytes"
      },
      {
            "s": 117,
            "l": 65,
            "c": "scriptsig",
            "n": "Input 0 public key",
            "d": "uncompressed public key"
      },
      {
            "s": 182,
            "l": 4,
            "c": "seq",
            "n": "Input 0 sequence",
            "d": "0xffffffff \u2014 final"
      },
      {
            "s": 186,
            "l": 1,
            "c": "varint",
            "n": "Output count",
            "d": "2 outputs"
      },
      {
            "s": 187,
            "l": 8,
            "c": "value",
            "n": "Output 0 value",
            "d": "556,000,000 sats (5.56000000 BTC)"
      },
      {
            "s": 195,
            "l": 1,
            "c": "varint",
            "n": "Output 0 scriptPubKey length",
            "d": "25 bytes"
      },
      {
            "s": 196,
            "l": 25,
            "c": "spk",
            "n": "Output 0 scriptPubKey",
            "d": "P2PKH \u2014 25 bytes"
      },
      {
            "s": 221,
            "l": 8,
            "c": "value",
            "n": "Output 1 value",
            "d": "4,444,000,000 sats (44.44000000 BTC)"
      },
      {
            "s": 229,
            "l": 1,
            "c": "varint",
            "n": "Output 1 scriptPubKey length",
            "d": "25 bytes"
      },
      {
            "s": 230,
            "l": 25,
            "c": "spk",
            "n": "Output 1 scriptPubKey",
            "d": "P2PKH \u2014 25 bytes"
      },
      {
            "s": 255,
            "l": 4,
            "c": "locktime",
            "n": "Locktime",
            "d": "0 \u2014 no lock"
      }
]
  },
  p2sh_450k: {
    title: "Block 450,000 — P2SH 2-of-3 Multisig (370 bytes)",
    link: "https://mempool.space/tx/521f7c6781ced91da6cc8eb4c64b283d2e99f98627daf8a3a0c60432d8e8f601",
    hex: "01000000013531ae78acdb96f4cdc36a91327bbc68ae53cb7edf13e2bb4e9b4553b229347d00000000fdfd0000473044022027eec2f3081b87d271e32e126c9ccb4d2c4afa7ef14f7cff644723784b720ede02203e278a13e3544bd32abe6592e4e17a7331272db4a2b780113ed24e3ca3c37f32014830450221009e450de0b27f95db02d7ab8b5943c62b8e2f50eabfb017f509684c4f58892d7802203b8640c5f17b8e6239a65f66bbb26ea952dac9d0eefffd114d97878b2ac1da4f014c69522102ca355b567bff51c9b4a1c1590e25f685f8d12273efb7f7685a50e546786d0de72103e5fa93cffa7533c6b68906c4a9b8665f5167f3ed95b830328835ca4d39b6495f2103ee6664f625e0a44fad0ad53ae1ecdc7c7239346b81514e8f87cfd2be4f8fec2153aeffffffff0220d775010000000017a9143aa40fcb5b0f6b41c7eb67f8c2fc627da9d49b4487eced0f000000000017a9148d146d695f2ffb87b61ad06c4d86d9b7bee68a0f8700000000",
    fields: [
      {
            "s": 0,
            "l": 4,
            "c": "version",
            "n": "Version",
            "d": "Version 1"
      },
      {
            "s": 4,
            "l": 1,
            "c": "varint",
            "n": "Input count",
            "d": "1 input"
      },
      {
            "s": 5,
            "l": 32,
            "c": "txid",
            "n": "Input 0 prev txid",
            "d": "7d3429b253459b4ebbe2..."
      },
      {
            "s": 37,
            "l": 4,
            "c": "vout",
            "n": "Input 0 prev vout",
            "d": "Output index 0"
      },
      {
            "s": 41,
            "l": 3,
            "c": "varint",
            "n": "Input 0 scriptSig length",
            "d": "253 bytes"
      },
      {
            "s": 44,
            "l": 253,
            "c": "scriptsig",
            "n": "Input 0 scriptSig",
            "d": "253 bytes (P2SH redeem data)"
      },
      {
            "s": 297,
            "l": 4,
            "c": "seq",
            "n": "Input 0 sequence",
            "d": "0xffffffff \u2014 final"
      },
      {
            "s": 301,
            "l": 1,
            "c": "varint",
            "n": "Output count",
            "d": "2 outputs"
      },
      {
            "s": 302,
            "l": 8,
            "c": "value",
            "n": "Output 0 value",
            "d": "24,500,000 sats (0.24500000 BTC)"
      },
      {
            "s": 310,
            "l": 1,
            "c": "varint",
            "n": "Output 0 scriptPubKey length",
            "d": "23 bytes"
      },
      {
            "s": 311,
            "l": 23,
            "c": "spk",
            "n": "Output 0 scriptPubKey",
            "d": "P2SH \u2014 23 bytes"
      },
      {
            "s": 334,
            "l": 8,
            "c": "value",
            "n": "Output 1 value",
            "d": "1,043,948 sats (0.01043948 BTC)"
      },
      {
            "s": 342,
            "l": 1,
            "c": "varint",
            "n": "Output 1 scriptPubKey length",
            "d": "23 bytes"
      },
      {
            "s": 343,
            "l": 23,
            "c": "spk",
            "n": "Output 1 scriptPubKey",
            "d": "P2SH \u2014 23 bytes"
      },
      {
            "s": 366,
            "l": 4,
            "c": "locktime",
            "n": "Locktime",
            "d": "0 \u2014 no lock"
      }
]
  },
  segwit_481k: {
    title: "Block 481,824 — First SegWit Transaction (302 bytes)",
    link: "https://mempool.space/tx/8f907925d2ebe48765103e6845c06f1f2bb77c6adc1cc002865865eb5cfd5c1c",
    hex: "010000000001015836964079411659db5a4cfddd70e3f0de0261268f86c998a69a143f47c6c83800000000171600149445e8b825f1a17d5e091948545c90654096db68ffffffff02d8be04000000000017a91422c17a06117b40516f9826804800003562e834c98700000000000000004d6a4b424950313431205c6f2f2048656c6c6f20536567576974203a2d29206b656570206974207374726f6e6721204c4c415020426974636f696e20747769747465722e636f6d2f6b6873396e6502483045022100aaa281e0611ba0b5a2cd055f77e5594709d611ad1233e7096394f64ffe16f5b202207e2dcc9ef3a54c24471799ab99f6615847b21be2a6b4e0285918fd025597c5740121021ec0613f21c4e81c4b300426e5e5d30fa651f41e9993223adbe74dbe603c74fb00000000",
    fields: [
      {
            "s": 0,
            "l": 4,
            "c": "version",
            "n": "Version",
            "d": "Version 1"
      },
      {
            "s": 4,
            "l": 1,
            "c": "marker",
            "n": "SegWit marker",
            "d": "0x00 \u2014 signals SegWit format"
      },
      {
            "s": 5,
            "l": 1,
            "c": "marker",
            "n": "SegWit flag",
            "d": "0x01 \u2014 witness data follows after outputs"
      },
      {
            "s": 6,
            "l": 1,
            "c": "varint",
            "n": "Input count",
            "d": "1 input"
      },
      {
            "s": 7,
            "l": 32,
            "c": "txid",
            "n": "Input 0 prev txid",
            "d": "38c8c6473f149aa698c9..."
      },
      {
            "s": 39,
            "l": 4,
            "c": "vout",
            "n": "Input 0 prev vout",
            "d": "Output index 0"
      },
      {
            "s": 43,
            "l": 1,
            "c": "varint",
            "n": "Input 0 scriptSig length",
            "d": "23 bytes"
      },
      {
            "s": 44,
            "l": 23,
            "c": "scriptsig",
            "n": "Input 0 scriptSig",
            "d": "23 bytes"
      },
      {
            "s": 67,
            "l": 4,
            "c": "seq",
            "n": "Input 0 sequence",
            "d": "0xffffffff \u2014 final"
      },
      {
            "s": 71,
            "l": 1,
            "c": "varint",
            "n": "Output count",
            "d": "2 outputs"
      },
      {
            "s": 72,
            "l": 8,
            "c": "value",
            "n": "Output 0 value",
            "d": "311,000 sats (0.00311000 BTC)"
      },
      {
            "s": 80,
            "l": 1,
            "c": "varint",
            "n": "Output 0 scriptPubKey length",
            "d": "23 bytes"
      },
      {
            "s": 81,
            "l": 23,
            "c": "spk",
            "n": "Output 0 scriptPubKey",
            "d": "P2SH \u2014 23 bytes"
      },
      {
            "s": 104,
            "l": 8,
            "c": "value",
            "n": "Output 1 value",
            "d": "0 sats (0.00000000 BTC)"
      },
      {
            "s": 112,
            "l": 1,
            "c": "varint",
            "n": "Output 1 scriptPubKey length",
            "d": "77 bytes"
      },
      {
            "s": 113,
            "l": 77,
            "c": "spk",
            "n": "Output 1 scriptPubKey",
            "d": "OP_RETURN \u2014 77 bytes"
      },
      {
            "s": 190,
            "l": 1,
            "c": "witness",
            "n": "Witness 0 stack items",
            "d": "2 items"
      },
      {
            "s": 192,
            "l": 71,
            "c": "witness",
            "n": "Witness 0 DER sig",
            "d": "71-byte signature"
      },
      {
            "s": 263,
            "l": 1,
            "c": "sighash",
            "n": "Witness 0 sighash",
            "d": "0x01 = SIGHASH_ALL"
      },
      {
            "s": 265,
            "l": 33,
            "c": "witness",
            "n": "Witness 0[1]",
            "d": "compressed pubkey"
      },
      {
            "s": 298,
            "l": 4,
            "c": "locktime",
            "n": "Locktime",
            "d": "0 \u2014 no lock"
      }
]
  },
  taproot_709k: {
    title: "Block 709,635 — First Taproot Spend (220 bytes)",
    link: "https://mempool.space/tx/33e794d097969002ee05d336686fc03c9e15a597c1b9827669460fac98799036",
    hex: "01000000000101d1f1c1f8cdf6759167b90f52c9ad358a369f95284e841d7a2536cef31c0549580100000000fdffffff020000000000000000316a2f49206c696b65205363686e6f7272207369677320616e6420492063616e6e6f74206c69652e204062697462756734329e06010000000000225120a37c3903c8d0db6512e2b40b0dffa05e5a3ab73603ce8c9c4b7771e5412328f90140a60c383f71bac0ec919b1d7dbc3eb72dd56e7aa99583615564f9f99b8ae4e837b758773a5b2e4c51348854c8389f008e05029db7f464a5ff2e01d5e6e626174affd30a00",
    fields: [
      {
            "s": 0,
            "l": 4,
            "c": "version",
            "n": "Version",
            "d": "Version 1"
      },
      {
            "s": 4,
            "l": 1,
            "c": "marker",
            "n": "SegWit marker",
            "d": "0x00 \u2014 signals SegWit format"
      },
      {
            "s": 5,
            "l": 1,
            "c": "marker",
            "n": "SegWit flag",
            "d": "0x01 \u2014 witness data follows after outputs"
      },
      {
            "s": 6,
            "l": 1,
            "c": "varint",
            "n": "Input count",
            "d": "1 input"
      },
      {
            "s": 7,
            "l": 32,
            "c": "txid",
            "n": "Input 0 prev txid",
            "d": "5849051cf3ce36257a1d..."
      },
      {
            "s": 39,
            "l": 4,
            "c": "vout",
            "n": "Input 0 prev vout",
            "d": "Output index 1"
      },
      {
            "s": 43,
            "l": 1,
            "c": "varint",
            "n": "Input 0 scriptSig length",
            "d": "0 bytes"
      },
      {
            "s": 44,
            "l": 4,
            "c": "seq",
            "n": "Input 0 sequence",
            "d": "0xfffffffd \u2014 RBF signaling"
      },
      {
            "s": 48,
            "l": 1,
            "c": "varint",
            "n": "Output count",
            "d": "2 outputs"
      },
      {
            "s": 49,
            "l": 8,
            "c": "value",
            "n": "Output 0 value",
            "d": "0 sats (0.00000000 BTC)"
      },
      {
            "s": 57,
            "l": 1,
            "c": "varint",
            "n": "Output 0 scriptPubKey length",
            "d": "49 bytes"
      },
      {
            "s": 58,
            "l": 49,
            "c": "spk",
            "n": "Output 0 scriptPubKey",
            "d": "OP_RETURN \u2014 49 bytes"
      },
      {
            "s": 107,
            "l": 8,
            "c": "value",
            "n": "Output 1 value",
            "d": "67,230 sats (0.00067230 BTC)"
      },
      {
            "s": 115,
            "l": 1,
            "c": "varint",
            "n": "Output 1 scriptPubKey length",
            "d": "34 bytes"
      },
      {
            "s": 116,
            "l": 34,
            "c": "spk",
            "n": "Output 1 scriptPubKey",
            "d": "P2TR \u2014 34 bytes"
      },
      {
            "s": 150,
            "l": 1,
            "c": "witness",
            "n": "Witness 0 stack items",
            "d": "1 items"
      },
      {
            "s": 152,
            "l": 64,
            "c": "witness",
            "n": "Witness 0 Schnorr sig",
            "d": "64-byte Schnorr signature (default SIGHASH_ALL)"
      },
      {
            "s": 216,
            "l": 4,
            "c": "locktime",
            "n": "Locktime",
            "d": "709631 \u2014 block 709,631"
      }
    ]
  },
  p2wpkh_600k: {
    title: "Block 600,000 — P2WPKH Native SegWit (222 bytes)",
    link: "https://mempool.space/tx/cafee3cf4697040c35ec0f3bd3778e47c569bd4afbdc81f179be9333a1c67afb",
    hex: "02000000000101349c42d8ae7a0c466ff82e2d3a28867e2165c006ce3b4f802027465545aa387d0000000000ffffffff02a8fc0000000000001600146a3511333f288787cad59d7b21339b2c95094520f460000000000000160014f6d9d13d3d3595c2de97975505ce0897bccce83a0247304402205a4151a5dae25be5c482e72c3480ec73683b91b841c68dc4bc931ad26d53372b02205f9285bf077bc7a9fce1abd1d62a128870be649136a27a8b14a964cf956ebfdc0121033fed439a1f0a40ccbc3fc839db7a42fe26b2d90eee923b5212067c25c06e033100000000",
    fields: [{"s": 0, "l": 4, "c": "version", "n": "Version", "d": "Version 2"}, {"s": 4, "l": 1, "c": "marker", "n": "SegWit marker", "d": "0x00 \u2014 signals SegWit format"}, {"s": 5, "l": 1, "c": "marker", "n": "SegWit flag", "d": "0x01 \u2014 witness data follows"}, {"s": 6, "l": 1, "c": "varint", "n": "Input count", "d": "1 input"}, {"s": 7, "l": 32, "c": "txid", "n": "Input 0 prev txid", "d": "7d38aa4555462720804f..."}, {"s": 39, "l": 4, "c": "vout", "n": "Input 0 prev vout", "d": "Index 0"}, {"s": 43, "l": 1, "c": "varint", "n": "Input 0 scriptSig len", "d": "0 bytes"}, {"s": 44, "l": 4, "c": "seq", "n": "Input 0 sequence", "d": "0xffffffff \u2014 final"}, {"s": 48, "l": 1, "c": "varint", "n": "Output count", "d": "2 outputs"}, {"s": 49, "l": 8, "c": "value", "n": "Output 0 value", "d": "64,680 sats (0.00064680 BTC)"}, {"s": 57, "l": 1, "c": "varint", "n": "Output 0 spk len", "d": "22 bytes"}, {"s": 58, "l": 22, "c": "spk", "n": "Output 0 scriptPubKey", "d": "P2WPKH \u2014 22 bytes"}, {"s": 80, "l": 8, "c": "value", "n": "Output 1 value", "d": "24,820 sats (0.00024820 BTC)"}, {"s": 88, "l": 1, "c": "varint", "n": "Output 1 spk len", "d": "22 bytes"}, {"s": 89, "l": 22, "c": "spk", "n": "Output 1 scriptPubKey", "d": "P2WPKH \u2014 22 bytes"}, {"s": 111, "l": 1, "c": "witness", "n": "Witness 0 items", "d": "2 items"}, {"s": 113, "l": 70, "c": "witness", "n": "Witness 0 DER sig", "d": "70-byte signature"}, {"s": 183, "l": 1, "c": "sighash", "n": "Witness 0 sighash", "d": "0x01 = SIGHASH_ALL"}, {"s": 185, "l": 33, "c": "witness", "n": "Witness 0[1]", "d": "compressed pubkey (33 bytes)"}, {"s": 218, "l": 4, "c": "locktime", "n": "Locktime", "d": "0 \u2014 no lock"}]
  },
  p2wsh_multisig: {
    title: "Block 941,495 — P2WSH 2-of-3 Multisig (478 bytes)",
    link: "https://mempool.space/tx/683020d1f6a2615ef6b2a78bc6c0d2eb4148329d7d2bdcc64253840b5590fea8",
    hex: "010000000001018151ebddee13cbf4740bcba9c2439e4404500fc171b9d6ac5fd8c4b332b248f20500000000fdffffff0417667f0200000000220020d04ebd27ff58c2570e1f0dabeab01ca24cf8d25a58671a8d3e7278674f4ab42350bc8702000000002200207bb8f5802ae446be4e5f7dde387ca1624faee09a8643a8c16ff87df4235e25846b97b70600000000220020288640f5a241effaf34459f9cb7fde9abfe8d54bcacfd2d85b636a7b4ff04ebafe340a0900000000220020fbce9790a9305962ed82077681e1967f5a2b903ecd09ec69b673bcf443c496e70400483045022100819942e36591ecc15b17be7ecc465b54acecb045099fd0b040cf6072e2a7788c02207720eb0b28c2cea809ac3c030a78d3ff8398fe2159899be266c1ca7c376d11ae01473044022100d3ef1c92232216b68e124956c7b4271565bad23e1a08346604ca22686ce63517021f7876f35d641da7dbce49d3ab77aed1f96411b3877dc4ff2aea6d390202bdf301695221030d02b96a6a18a12e7d97a975a8fccaa85e566cda4aa3fe352f32abda8ef3502b2102292535dc334442c8d86929ea8d712b03bf9ea21afa8686840df604a936b7d8ac2102fa4126335c2ab7e4f851f7283a41cb30c16ecf5ec67b63f6a52fb6f31ab9826853ae00000000",
    fields: [{"s": 0, "l": 4, "c": "version", "n": "Version", "d": "Version 1"}, {"s": 4, "l": 1, "c": "marker", "n": "SegWit marker", "d": "0x00 \u2014 signals SegWit format"}, {"s": 5, "l": 1, "c": "marker", "n": "SegWit flag", "d": "0x01 \u2014 witness data follows"}, {"s": 6, "l": 1, "c": "varint", "n": "Input count", "d": "1 input"}, {"s": 7, "l": 32, "c": "txid", "n": "Input 0 prev txid", "d": "f248b232b3c4d85facd6..."}, {"s": 39, "l": 4, "c": "vout", "n": "Input 0 prev vout", "d": "Index 5"}, {"s": 43, "l": 1, "c": "varint", "n": "Input 0 scriptSig len", "d": "0 bytes"}, {"s": 44, "l": 4, "c": "seq", "n": "Input 0 sequence", "d": "0xfffffffd \u2014 RBF"}, {"s": 48, "l": 1, "c": "varint", "n": "Output count", "d": "4 outputs"}, {"s": 49, "l": 8, "c": "value", "n": "Output 0 value", "d": "41,903,639 sats (0.41903639 BTC)"}, {"s": 57, "l": 1, "c": "varint", "n": "Output 0 spk len", "d": "34 bytes"}, {"s": 58, "l": 34, "c": "spk", "n": "Output 0 scriptPubKey", "d": "P2WSH \u2014 34 bytes"}, {"s": 92, "l": 8, "c": "value", "n": "Output 1 value", "d": "42,450,000 sats (0.42450000 BTC)"}, {"s": 100, "l": 1, "c": "varint", "n": "Output 1 spk len", "d": "34 bytes"}, {"s": 101, "l": 34, "c": "spk", "n": "Output 1 scriptPubKey", "d": "P2WSH \u2014 34 bytes"}, {"s": 135, "l": 8, "c": "value", "n": "Output 2 value", "d": "112,695,147 sats (1.12695147 BTC)"}, {"s": 143, "l": 1, "c": "varint", "n": "Output 2 spk len", "d": "34 bytes"}, {"s": 144, "l": 34, "c": "spk", "n": "Output 2 scriptPubKey", "d": "P2WSH \u2014 34 bytes"}, {"s": 178, "l": 8, "c": "value", "n": "Output 3 value", "d": "151,663,870 sats (1.51663870 BTC)"}, {"s": 186, "l": 1, "c": "varint", "n": "Output 3 spk len", "d": "34 bytes"}, {"s": 187, "l": 34, "c": "spk", "n": "Output 3 scriptPubKey", "d": "P2WSH \u2014 34 bytes"}, {"s": 221, "l": 1, "c": "witness", "n": "Witness 0 items", "d": "4 items"}, {"s": 223, "l": 0, "c": "witness", "n": "Witness 0[0]", "d": "empty (witness reserved)"}, {"s": 224, "l": 72, "c": "witness", "n": "Witness 0[1]", "d": "72 bytes"}, {"s": 297, "l": 71, "c": "witness", "n": "Witness 0[2]", "d": "71 bytes"}, {"s": 369, "l": 105, "c": "witness", "n": "Witness 0[3]", "d": "105 bytes"}, {"s": 474, "l": 4, "c": "locktime", "n": "Locktime", "d": "0 \u2014 no lock"}]
  },
  tapscript_709k: {
    title: "Block 709,635 — First Tapscript Spend (358 bytes)",
    link: "https://mempool.space/tx/37777defed8717c581b4c0509329550e344bdc14ac38f71fc050096887e535c8",
    hex: "020000000001027bc0bba407bc67178f100e352bf6e047fae4cbf960d783586cb5e430b3b700e70000000000feffffff7bc0bba407bc67178f100e352bf6e047fae4cbf960d783586cb5e430b3b700e70100000000feffffff01b4ba0e0000000000160014173fd310e9db2c7e9550ce0f03f1e6c01d833aa90140134896c42cd95680b048845847c8054756861ffab7d4abab72f6508d67d1ec0c590287ec2161dd7884983286e1cd56ce65c08a24ee0476ede92678a93b1b180c03407b5d614a4610bf9196775791fcc589597ca066dcd10048e004cd4c7341bb4bb90cee4705192f3f7db524e8067a5222c7f09baf29ef6b805b8327ecd1e5ab83ca2220f5b059b9a72298ccbefff59d9b943f7e0fc91d8a3b944a95e7b6390cc99eb5f4ac41c0d9dfdf0fe3c83e9870095d67fff59a8056dad28c6dfb944bb71cf64b90ace9a7776b22a1185fb2dc9524f6b178e2693189bf01655d7f38f043923668dc5af45bffd30a00",
    fields: [{"s": 0, "l": 4, "c": "version", "n": "Version", "d": "Version 2"}, {"s": 4, "l": 1, "c": "marker", "n": "SegWit marker", "d": "0x00 \u2014 signals SegWit format"}, {"s": 5, "l": 1, "c": "marker", "n": "SegWit flag", "d": "0x01 \u2014 witness data follows"}, {"s": 6, "l": 1, "c": "varint", "n": "Input count", "d": "2 inputs"}, {"s": 7, "l": 32, "c": "txid", "n": "Input 0 prev txid", "d": "e700b7b330e4b56c5883..."}, {"s": 39, "l": 4, "c": "vout", "n": "Input 0 prev vout", "d": "Index 0"}, {"s": 43, "l": 1, "c": "varint", "n": "Input 0 scriptSig len", "d": "0 bytes"}, {"s": 44, "l": 4, "c": "seq", "n": "Input 0 sequence", "d": "0xfffffffe"}, {"s": 48, "l": 32, "c": "txid", "n": "Input 1 prev txid", "d": "e700b7b330e4b56c5883..."}, {"s": 80, "l": 4, "c": "vout", "n": "Input 1 prev vout", "d": "Index 1"}, {"s": 84, "l": 1, "c": "varint", "n": "Input 1 scriptSig len", "d": "0 bytes"}, {"s": 85, "l": 4, "c": "seq", "n": "Input 1 sequence", "d": "0xfffffffe"}, {"s": 89, "l": 1, "c": "varint", "n": "Output count", "d": "1 output"}, {"s": 90, "l": 8, "c": "value", "n": "Output 0 value", "d": "965,300 sats (0.00965300 BTC)"}, {"s": 98, "l": 1, "c": "varint", "n": "Output 0 spk len", "d": "22 bytes"}, {"s": 99, "l": 22, "c": "spk", "n": "Output 0 scriptPubKey", "d": "P2WPKH \u2014 22 bytes"}, {"s": 121, "l": 1, "c": "witness", "n": "Witness 0 items", "d": "1 item"}, {"s": 123, "l": 64, "c": "witness", "n": "Witness 0 Schnorr sig", "d": "64-byte Schnorr signature (default ALL)"}, {"s": 187, "l": 1, "c": "witness", "n": "Witness 1 items", "d": "3 items"}, {"s": 189, "l": 64, "c": "witness", "n": "Witness 1 Schnorr sig", "d": "64-byte Schnorr signature (default ALL)"}, {"s": 254, "l": 34, "c": "witness", "n": "Witness 1[1]", "d": "34 bytes"}, {"s": 289, "l": 65, "c": "witness", "n": "Witness 1[2]", "d": "65 bytes"}, {"s": 354, "l": 4, "c": "locktime", "n": "Locktime", "d": "709631 \u2014 block 709,631"}]
  },
  coinbase_840k: {
    title: "Block 840,000 — 4th Halving Coinbase (316 bytes)",
    link: "https://mempool.space/tx/a0db149ace545beabbd87a8d6b20ffd6aa3b5a50e58add49a3d435f898c272cf",
    hex: "010000000001010000000000000000000000000000000000000000000000000000000000000000ffffffff600340d10c192f5669614254432f4d696e65642062792062757a7a3132302f2cfabe6d6d144b553283a6e1a150c9989428c0695e3a1bef7d482ed1f829bbe25897fd37dc10000000000000001058a4c9000cc3a31889b38ae08249000000000000ffffffff03fb80e4f2000000001976a914536ffa992491508dca0354e52f32a3a7a679a53a88ac00000000000000002b6a2952534b424c4f434b3a52e15efafb3e2cf6dc2fc0e6bde5cb1d7d2143f1e089bd874e6b7913005fb2a00000000000000000266a24aa21a9ed88601d3d03ccce017fe2131c4c95a7292e4372983148e62996bb5e2de0e4d1d80120000000000000000000000000000000000000000000000000000000000000000000000000",
    fields: [{"s": 0, "l": 4, "c": "version", "n": "Version", "d": "Version 1"}, {"s": 4, "l": 1, "c": "marker", "n": "SegWit marker", "d": "0x00 \u2014 signals SegWit format"}, {"s": 5, "l": 1, "c": "marker", "n": "SegWit flag", "d": "0x01 \u2014 witness data follows"}, {"s": 6, "l": 1, "c": "varint", "n": "Input count", "d": "1 input"}, {"s": 7, "l": 32, "c": "txid", "n": "Input 0 prev txid", "d": "Coinbase (null)"}, {"s": 39, "l": 4, "c": "vout", "n": "Input 0 prev vout", "d": "0xFFFFFFFF (coinbase)"}, {"s": 43, "l": 1, "c": "varint", "n": "Input 0 scriptSig len", "d": "96 bytes"}, {"s": 44, "l": 96, "c": "scriptsig", "n": "Input 0 coinbase data", "d": "96 bytes (block height + miner tag + nonce)"}, {"s": 140, "l": 4, "c": "seq", "n": "Input 0 sequence", "d": "0xffffffff \u2014 final"}, {"s": 144, "l": 1, "c": "varint", "n": "Output count", "d": "3 outputs"}, {"s": 145, "l": 8, "c": "value", "n": "Output 0 value", "d": "4,075,061,499 sats (40.75061499 BTC)"}, {"s": 153, "l": 1, "c": "varint", "n": "Output 0 spk len", "d": "25 bytes"}, {"s": 154, "l": 25, "c": "spk", "n": "Output 0 scriptPubKey", "d": "P2PKH \u2014 25 bytes"}, {"s": 179, "l": 8, "c": "value", "n": "Output 1 value", "d": "0 sats (0.00000000 BTC)"}, {"s": 187, "l": 1, "c": "varint", "n": "Output 1 spk len", "d": "43 bytes"}, {"s": 188, "l": 43, "c": "spk", "n": "Output 1 scriptPubKey", "d": "OP_RETURN: \"RSKBLOCK:R\ufffd^\ufffd\ufffd>,\ufffd\ufffd/\ufffd\ufffd\ufffd\ufffd\ufffd\u001d}!C\ufffd\ufffd\ufffd\ufffd\ufffdNky\u0013\u0000_\ufffd\" \u2014 43 bytes"}, {"s": 231, "l": 8, "c": "value", "n": "Output 2 value", "d": "0 sats (0.00000000 BTC)"}, {"s": 239, "l": 1, "c": "varint", "n": "Output 2 spk len", "d": "38 bytes"}, {"s": 240, "l": 38, "c": "spk", "n": "Output 2 scriptPubKey", "d": "OP_RETURN: \"\ufffd!\ufffd\ufffd\ufffd`\u001d=\u0003\ufffd\ufffd\u0001\u007f\ufffd\u0013\u001cL\ufffd\ufffd).Cr\ufffd1H\ufffd)\ufffd\ufffd^-\ufffd\ufffd\ufffd\ufffd\" \u2014 38 bytes"}, {"s": 278, "l": 1, "c": "witness", "n": "Witness 0 items", "d": "1 item"}, {"s": 280, "l": 32, "c": "witness", "n": "Witness 0[0]", "d": "32-byte hash or key"}, {"s": 312, "l": 4, "c": "locktime", "n": "Locktime", "d": "0 \u2014 no lock"}]
  },
  opreturn_308k: {
    title: "Block 308,570 — OP_RETURN 'charley loves heidi' (254 bytes)",
    link: "https://mempool.space/tx/8bae12b5f4c088d940733dcd1455efc6a3a69cf9340e17a981286d3778615684",
    hex: "0100000001c858ba5f607d762fe5be1dfe97ddc121827895c2562c4348d69d02b91dbb408e010000008b4830450220446df4e6b875af246800c8c976de7cd6d7d95016c4a8f7bcdbba81679cbda242022100c1ccfacfeb5e83087894aa8d9e37b11f5c054a75d030d5bfd94d17c5bc953d4a0141045901f6367ea950a5665335065342b952c5d5d60607b3cdc6c69a03df1a6b915aa02eb5e07095a2548a98dcdd84d875c6a3e130bafadfd45e694a3474e71405a4ffffffff020000000000000000156a13636861726c6579206c6f766573206865696469400d0300000000001976a914b8268ce4d481413c4e848ff353cd16104291c45b88ac00000000",
    fields: [{"s": 0, "l": 4, "c": "version", "n": "Version", "d": "Version 1"}, {"s": 4, "l": 1, "c": "varint", "n": "Input count", "d": "1 input"}, {"s": 5, "l": 32, "c": "txid", "n": "Input 0 prev txid", "d": "8e40bb1db9029dd64843..."}, {"s": 37, "l": 4, "c": "vout", "n": "Input 0 prev vout", "d": "Index 1"}, {"s": 41, "l": 1, "c": "varint", "n": "Input 0 scriptSig len", "d": "139 bytes"}, {"s": 42, "l": 72, "c": "scriptsig", "n": "Input 0 DER signature", "d": "72-byte ECDSA signature"}, {"s": 114, "l": 1, "c": "sighash", "n": "Input 0 sighash", "d": "0x01 = SIGHASH_ALL"}, {"s": 115, "l": 1, "c": "varint", "n": "Input 0 pubkey push", "d": "65 bytes"}, {"s": 116, "l": 65, "c": "scriptsig", "n": "Input 0 public key", "d": "uncompressed public key"}, {"s": 181, "l": 4, "c": "seq", "n": "Input 0 sequence", "d": "0xffffffff \u2014 final"}, {"s": 185, "l": 1, "c": "varint", "n": "Output count", "d": "2 outputs"}, {"s": 186, "l": 8, "c": "value", "n": "Output 0 value", "d": "0 sats (0.00000000 BTC)"}, {"s": 194, "l": 1, "c": "varint", "n": "Output 0 spk len", "d": "21 bytes"}, {"s": 195, "l": 21, "c": "spk", "n": "Output 0 scriptPubKey", "d": "OP_RETURN: \"charley loves heidi\" \u2014 21 bytes"}, {"s": 216, "l": 8, "c": "value", "n": "Output 1 value", "d": "200,000 sats (0.00200000 BTC)"}, {"s": 224, "l": 1, "c": "varint", "n": "Output 1 spk len", "d": "25 bytes"}, {"s": 225, "l": 25, "c": "spk", "n": "Output 1 scriptPubKey", "d": "P2PKH \u2014 25 bytes"}, {"s": 250, "l": 4, "c": "locktime", "n": "Locktime", "d": "0 \u2014 no lock"}]
  },
  inscription_reveal: {
    title: "Block 767,430 — Inscription #0 Reveal (1,040 bytes)",
    link: "https://mempool.space/tx/6fb976ab49dcec017f1e201e84395983204ae1a7c2abf7ced0a85d692e442799",
    hex: "01000000000101586379b362e6d8bbd0f722617e428940da2012357fd8e0eded0be66766da4b270000000000fdffffff01ce2500000000000016001461c57c484193abbaada4c50538b77d33c5a18f5f0340152b336f7b6fc69be82df72bb4653eed7e075da88c491c0ad76451fcf0514dd667702aabdeca72cea1427124fc511da6d9ffb43b7e32b908fcef169b19dfc1f6fd5503204a3ca2cf35f7902df1215f823d977df1174048b062e03a44f71c2ee736a60cc5ac0063036f7264010109696d6167652f706e67004d080289504e470d0a1a0a0000000d49484452000000640000006401030000004a2c071700000006504c5445ffffff00000055c2d37e000002ce4944415438cb95d44b6813411807f0944a13105d14b4146916c1b33d150b7d2ce45ab027295a4b0e1e4a5b4a2b4512fac8563c78509abb68051151aacda1600b4db2a1789162021e046d934dc921859addc4906c92dd9dbf21333b01c143e7f6e39bef3133ecbaceb824acb5d109d4da12b22ed2d68808a1bdb50e94b33ccd006c9ee8d624ac5b8ec4b4aa0464deed50559665a78cacc6ba1539c1044df627c18a76a8a5c668090bac4118440719600dc2a8164086a804d5ac544c84984a5aa1aa950895f7260a556861aade5fea5c559d0d304da2528131ce4ea76a958a86793a9a9437eb65d302531db51cca4c32718de86b02e8d8c13a92b7e5728e2a108031093b4d35370ff31ac80faa19d56dee59e20c8b45afdb3bc5a79f59dec373abc6974b2c2f985d18361e27584df92013d7234b32d5e07ec3ab9f3f59a6b3f487b11191483fd5e02659d7fa1a7b549280f52d898854bd22929a8c6ef628e3188bfb6d3f9520226dc8f03209782d4a84c9bd495e197d8d28bf794554c810d37e43c2b39315a683cc6a776ac95176c1368e131653b0d3dcab751e51758d08a64984e72c26c3e8058eb8aa17b80419bfdf01192a11f8b92d035412b07d5781f32a32c9dfd7a1d25b5a8599d4966150190a36744d110109b16c4b960ad12f62aaa58ed371e2f78fd9f78a2d99776aaaf2a0324165a97f52f1694c5141a94e45bf41a13ac5ce624f5a69b4e4aa92ef4ba35fe70bb4437d73a0789c7bb14d155a216e4bc8a7d86b3ed16d83d4242a0965d3ac3b6710b0928fe655c26e8228cd392316550751888e48d1f9fc5244278b59a65b01a2dbe935a69ed4e1446891c1e58ddf781b8e38ba183b34035b8e041940860b0008dfa9787c22dfe90e1ab1dc1157e0657eb8ad398fef6a5bd31edfe5ffc5748fcf6b71cd020d1eebfad0ccfbc8f5a999c7e57ee4f15d6957319add7995cedde664bb5c684e5d73d4a103a4e8c8650266962bf4e67d24c125dae3f8e73f78b6f5177fb5c56a2d73fc4b0000000049454e44ae4260826821c04a3ca2cf35f7902df1215f823d977df1174048b062e03a44f71c2ee736a60cc500000000",
    fields: [{"s": 0, "l": 4, "c": "version", "n": "Version", "d": "Version 1"}, {"s": 4, "l": 1, "c": "marker", "n": "SegWit marker", "d": "0x00 \u2014 signals SegWit format"}, {"s": 5, "l": 1, "c": "marker", "n": "SegWit flag", "d": "0x01 \u2014 witness data follows"}, {"s": 6, "l": 1, "c": "varint", "n": "Input count", "d": "1 input"}, {"s": 7, "l": 32, "c": "txid", "n": "Input 0 prev txid", "d": "274bda6667e60bedede0..."}, {"s": 39, "l": 4, "c": "vout", "n": "Input 0 prev vout", "d": "Index 0"}, {"s": 43, "l": 1, "c": "varint", "n": "Input 0 scriptSig len", "d": "0 bytes"}, {"s": 44, "l": 4, "c": "seq", "n": "Input 0 sequence", "d": "0xfffffffd \u2014 RBF"}, {"s": 48, "l": 1, "c": "varint", "n": "Output count", "d": "1 output"}, {"s": 49, "l": 8, "c": "value", "n": "Output 0 value", "d": "9,678 sats (0.00009678 BTC)"}, {"s": 57, "l": 1, "c": "varint", "n": "Output 0 spk len", "d": "22 bytes"}, {"s": 58, "l": 22, "c": "spk", "n": "Output 0 scriptPubKey", "d": "P2WPKH \u2014 22 bytes"}, {"s": 80, "l": 1, "c": "witness", "n": "Witness 0 items", "d": "3 items"}, {"s": 82, "l": 64, "c": "witness", "n": "Witness 0 Schnorr sig", "d": "64-byte Schnorr signature (default ALL)"}, {"s": 149, "l": 853, "c": "witness", "n": "Witness 0[1]", "d": "853 bytes"}, {"s": 1003, "l": 33, "c": "witness", "n": "Witness 0[2]", "d": "compressed pubkey (33 bytes)"}, {"s": 1036, "l": 4, "c": "locktime", "n": "Locktime", "d": "0 \u2014 no lock"}]
  },
  runes_840k: {
    title: "Block 840,000 — First Rune Etching (330 bytes)",
    link: "https://mempool.space/tx/2bb85f4b004be6da54f766c17c1e855187327112c231ef2ff35ebad0ea67c69e",
    hex: "020000000001017fb9cc941aa0ca3aaf339783564d2d29ec3254a9128f5d49ad3eeb002aeb40ec0000000000000000000242342a6b000000002251203b8b3ab1453eb47e2d4903b963776680e30863df3625d3e74292338ae7928da10000000000000000246a5d21020704b5e1d8e1c8eeb788a30705a02d039f3e01020680dc9afd2808c7e8430a640340924b2624416402a52ed7cf4eba6b2c535d2def8e649a74ed97aaca5ec54881ef3b34da68bb13d76d6b420e60297a9247cb081d1e59cb2c260b1509cff25d4b3158204c04e894d5357840e324b24c959ca6a5082035f6ffae12f331202bc84bf4612eac0063036f7264010b2047f22ed15d3082f5e9a005864528e4f991ade841a9c5846e2c118425878b6be1010d09b530368c74df10a3036821c04c04e894d5357840e324b24c959ca6a5082035f6ffae12f331202bc84bf4612e00000000",
    fields: [{"s": 0, "l": 4, "c": "version", "n": "Version", "d": "Version 2"}, {"s": 4, "l": 1, "c": "marker", "n": "SegWit marker", "d": "0x00 \u2014 signals SegWit format"}, {"s": 5, "l": 1, "c": "marker", "n": "SegWit flag", "d": "0x01 \u2014 witness data follows"}, {"s": 6, "l": 1, "c": "varint", "n": "Input count", "d": "1 input"}, {"s": 7, "l": 32, "c": "txid", "n": "Input 0 prev txid", "d": "ec40eb2a00eb3ead495d..."}, {"s": 39, "l": 4, "c": "vout", "n": "Input 0 prev vout", "d": "Index 0"}, {"s": 43, "l": 1, "c": "varint", "n": "Input 0 scriptSig len", "d": "0 bytes"}, {"s": 44, "l": 4, "c": "seq", "n": "Input 0 sequence", "d": "0x00000000 \u2014 RBF"}, {"s": 48, "l": 1, "c": "varint", "n": "Output count", "d": "2 outputs"}, {"s": 49, "l": 8, "c": "value", "n": "Output 0 value", "d": "1,797,928,002 sats (17.97928002 BTC)"}, {"s": 57, "l": 1, "c": "varint", "n": "Output 0 spk len", "d": "34 bytes"}, {"s": 58, "l": 34, "c": "spk", "n": "Output 0 scriptPubKey", "d": "P2TR \u2014 34 bytes"}, {"s": 92, "l": 8, "c": "value", "n": "Output 1 value", "d": "0 sats (0.00000000 BTC)"}, {"s": 100, "l": 1, "c": "varint", "n": "Output 1 spk len", "d": "36 bytes"}, {"s": 101, "l": 36, "c": "spk", "n": "Output 1 scriptPubKey", "d": "OP_RETURN: \"!\u0002\u0007\u0004\ufffd\ufffd\ufffd\ufffd\ufffd\ufffd\ufffd\ufffd\ufffd\u0007\u0005\ufffd-\u0003\ufffd>\u0001\u0002\u0006\ufffd\ufffd\ufffd\ufffd(\b\ufffd\ufffdC\nd\" \u2014 36 bytes"}, {"s": 137, "l": 1, "c": "witness", "n": "Witness 0 items", "d": "3 items"}, {"s": 139, "l": 64, "c": "witness", "n": "Witness 0 Schnorr sig", "d": "64-byte Schnorr signature (default ALL)"}, {"s": 204, "l": 88, "c": "witness", "n": "Witness 0[1]", "d": "88 bytes"}, {"s": 293, "l": 33, "c": "witness", "n": "Witness 0[2]", "d": "compressed pubkey (33 bytes)"}, {"s": 326, "l": 4, "c": "locktime", "n": "Locktime", "d": "0 \u2014 no lock"}]
  }
};

// Color map
const COLORS = {
  version:  {bg:"rgba(41,98,255,0.12)", fg:"#2962ff"},
  varint:   {bg:"rgba(0,128,100,0.12)", fg:"#008064"},
  txid:     {bg:"rgba(0,150,180,0.10)", fg:"#0096b4"},
  vout:     {bg:"rgba(160,100,40,0.10)", fg:"#a06428"},
  scriptsig:{bg:"rgba(230,130,20,0.10)", fg:"#e68214"},
  sighash:  {bg:"rgba(220,53,69,0.15)", fg:"#dc3545"},
  seq:      {bg:"rgba(100,100,130,0.10)",fg:"#646482"},
  value:    {bg:"rgba(200,165,0,0.12)", fg:"#c8a500"},
  spk:      {bg:"rgba(80,160,0,0.10)",  fg:"#50a000"},
  locktime: {bg:"rgba(120,120,120,0.10)",fg:"#787878"},
  marker:   {bg:"rgba(180,0,120,0.12)", fg:"#b40078"},
  witness:  {bg:"rgba(128,0,200,0.10)", fg:"#8000c8"},
};

function initSpecimenHex() {
  document.querySelectorAll('.specimen-hex').forEach(container => {
    const specName = container.dataset.specimen;
    const spec = SPECIMENS[specName];
    if (!spec) { container.innerHTML = '<p>Unknown specimen</p>'; return; }

    const hex = spec.hex.replace(/\s/g, '').toLowerCase();
    const bytes = [];
    for (let i = 0; i < hex.length; i += 2) bytes.push(hex.substr(i, 2));

    // Build byte→field map
    const byteField = new Array(bytes.length).fill(null);
    spec.fields.forEach((f, fi) => {
      for (let i = f.s; i < f.s + f.l && i < bytes.length; i++) byteField[i] = fi;
    });

    // Render
    let hexHtml = '';
    for (let i = 0; i < bytes.length; i++) {
      const fi = byteField[i];
      const f = fi !== null ? spec.fields[fi] : null;
      const color = f ? (COLORS[f.c] || {fg:'#333',bg:'transparent'}) : {fg:'#333',bg:'transparent'};
      hexHtml += `<span class="sh-byte" data-fi="${fi !== null ? fi : -1}" style="color:${color.fg}">${bytes[i]}</span>`;
      if ((i + 1) % 16 === 0) hexHtml += '\n';
      else if ((i + 1) % 4 === 0) hexHtml += ' ';
    }

    const copyBtnId = `sh-copy-${specName}`;
    container.innerHTML = `
      <div class="sh-wrapper">
        <div class="sh-header">
          <span class="sh-title">${spec.title}</span>
          <span style="display:flex;align-items:center;gap:0.5rem">
            <button id="${copyBtnId}" style="font-size:0.72rem;background:var(--midnight,#191970);color:white;border:none;padding:0.25rem 0.6rem;border-radius:3px;cursor:pointer;font-family:Inter,system-ui,sans-serif">Copy Hex</button>
            <a class="sh-link" href="${spec.link}" target="_blank">mempool.space ↗</a>
          </span>
        </div>
        <div class="sh-explain" id="sh-explain-${specName}">Hover over any byte</div>
        <div class="sh-hex">${hexHtml}</div>
      </div>`;

    // Copy hex button
    const copyBtn = container.querySelector(`#${copyBtnId}`);
    copyBtn.addEventListener('click', () => {
      navigator.clipboard.writeText(hex).then(() => {
        const orig = copyBtn.textContent;
        copyBtn.textContent = 'Copied!';
        copyBtn.style.background = '#28a745';
        setTimeout(() => {
          copyBtn.textContent = orig;
          copyBtn.style.background = '';
        }, 1500);
      });
    });

    // Hover logic
    const wrapper = container.querySelector('.sh-wrapper');
    const explainEl = container.querySelector('.sh-explain');
    let currentFi = -1;

    wrapper.addEventListener('mouseover', (e) => {
      const span = e.target.closest('.sh-byte');
      if (!span) return;
      const fi = parseInt(span.dataset.fi);
      if (fi === currentFi || fi < 0) return;
      currentFi = fi;

      // Clear old highlights
      wrapper.querySelectorAll('.sh-byte.sh-hl').forEach(el => {
        el.classList.remove('sh-hl');
        el.style.background = '';
      });

      // Highlight this field
      const f = spec.fields[fi];
      const color = COLORS[f.c] || {bg:'rgba(247,147,26,0.2)'};
      wrapper.querySelectorAll(`[data-fi="${fi}"]`).forEach(el => {
        el.classList.add('sh-hl');
        el.style.background = color.bg;
      });

      // Update explanation
      explainEl.className = 'sh-explain sh-active';
      explainEl.innerHTML = `<strong>${f.n}</strong> &nbsp;·&nbsp; ${f.d} &nbsp;<span class="sh-meta">${f.l} byte${f.l!==1?'s':''} at offset ${f.s}</span>`;
    });

    wrapper.addEventListener('mouseleave', () => {
      currentFi = -1;
      wrapper.querySelectorAll('.sh-byte.sh-hl').forEach(el => {
        el.classList.remove('sh-hl');
        el.style.background = '';
      });
      explainEl.className = 'sh-explain';
      explainEl.innerHTML = 'Hover over any byte';
    });
  });
}

// Auto-init
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initSpecimenHex);
} else {
  initSpecimenHex();
}

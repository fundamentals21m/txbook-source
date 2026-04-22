#!/usr/bin/env python3
"""Web-native diagram replacements for TikZ diagrams.
Each function returns HTML/CSS for a specific diagram.
"""

def tx_four_fields():
    """Ch1: The four-field transaction structure (Version → Inputs → Outputs → Locktime)"""
    return '''<div style="display:flex;justify-content:center;align-items:center;gap:0.5rem;flex-wrap:wrap;margin:1.5rem 0;padding:1rem">
  <div style="background:rgba(41,98,255,0.1);border:2px solid #2962ff;border-radius:6px;padding:0.8rem 1.2rem;text-align:center;min-width:90px">
    <div style="font-weight:700;color:#2962ff;font-size:0.95rem">Version</div>
    <div style="font-size:0.7rem;color:#807669;margin-top:0.2rem">4 bytes</div>
    <div style="font-family:monospace;font-size:0.65rem;color:#807669;margin-top:0.1rem">offset 0</div>
  </div>
  <div style="color:#807669;font-size:1.5rem">→</div>
  <div style="background:rgba(220,50,50,0.08);border:2px solid #dc3232;border-radius:6px;padding:0.8rem 1.5rem;text-align:center;min-width:140px">
    <div style="font-weight:700;color:#dc3232;font-size:0.95rem">Inputs</div>
    <div style="font-size:0.7rem;color:#807669;margin-top:0.2rem">variable</div>
  </div>
  <div style="color:#807669;font-size:1.5rem">→</div>
  <div style="background:rgba(0,150,70,0.08);border:2px solid #009646;border-radius:6px;padding:0.8rem 1.5rem;text-align:center;min-width:140px">
    <div style="font-weight:700;color:#009646;font-size:0.95rem">Outputs</div>
    <div style="font-size:0.7rem;color:#807669;margin-top:0.2rem">variable</div>
  </div>
  <div style="color:#807669;font-size:1.5rem">→</div>
  <div style="background:rgba(120,120,120,0.08);border:2px solid #787878;border-radius:6px;padding:0.8rem 1.2rem;text-align:center;min-width:90px">
    <div style="font-weight:700;color:#787878;font-size:0.95rem">Locktime</div>
    <div style="font-size:0.7rem;color:#807669;margin-top:0.2rem">4 bytes</div>
    <div style="font-family:monospace;font-size:0.65rem;color:#807669;margin-top:0.1rem">offset 271</div>
  </div>
</div>'''


def script_eval_model():
    """Ch2: Two-phase Script evaluation (scriptSig → stack → scriptPubKey)"""
    return '''<div style="display:flex;justify-content:center;align-items:center;gap:0.8rem;flex-wrap:wrap;margin:1.5rem 0;padding:1rem">
  <div style="background:rgba(230,130,20,0.1);border:2px solid #e68214;border-radius:8px;padding:1rem 1.5rem;text-align:center">
    <div style="font-weight:700;color:#e68214;font-size:0.9rem">Phase 1</div>
    <div style="font-weight:700;font-size:1rem;margin:0.3rem 0">scriptSig</div>
    <div style="font-size:0.75rem;color:#807669">Execute unlocking script</div>
    <div style="font-size:0.75rem;color:#807669">Result: stack state</div>
  </div>
  <div style="text-align:center">
    <div style="color:#807669;font-size:1.5rem">→</div>
    <div style="font-size:0.65rem;color:#807669">copy stack</div>
  </div>
  <div style="background:rgba(25,25,112,0.06);border:2px solid #191970;border-radius:8px;padding:1rem;text-align:center;min-width:80px">
    <div style="font-size:2rem">📚</div>
    <div style="font-weight:700;font-size:0.85rem;color:#191970;margin-top:0.2rem">Stack</div>
  </div>
  <div style="text-align:center">
    <div style="color:#807669;font-size:1.5rem">→</div>
    <div style="font-size:0.65rem;color:#807669">execute on</div>
  </div>
  <div style="background:rgba(80,160,0,0.08);border:2px solid #50a000;border-radius:8px;padding:1rem 1.5rem;text-align:center">
    <div style="font-weight:700;color:#50a000;font-size:0.9rem">Phase 2</div>
    <div style="font-weight:700;font-size:1rem;margin:0.3rem 0">scriptPubKey</div>
    <div style="font-size:0.75rem;color:#807669">Execute locking script</div>
    <div style="font-size:0.75rem;color:#807669">Result: TRUE or FALSE</div>
  </div>
</div>'''


def sighash_circular():
    """Ch3: The sighash circular dependency problem"""
    return '''<div style="text-align:center;margin:1.5rem 0;padding:1.5rem">
  <div style="display:inline-block;position:relative;width:280px;height:280px">
    <div style="position:absolute;top:0;left:50%;transform:translateX(-50%);background:#fafaf5;border:2px solid #191970;border-radius:8px;padding:0.6rem 1.2rem;font-weight:700;color:#191970">Transaction</div>
    <div style="position:absolute;bottom:0;left:50%;transform:translateX(-50%);background:#fafaf5;border:2px solid #e68214;border-radius:8px;padding:0.6rem 1.2rem;font-weight:700;color:#e68214">Signature</div>
    <div style="position:absolute;top:55px;right:10px;font-size:0.8rem;color:#807669;transform:rotate(90deg)">contains ↓</div>
    <div style="position:absolute;bottom:55px;left:10px;font-size:0.8rem;color:#807669;transform:rotate(-90deg)">signs ↓</div>
    <svg viewBox="0 0 280 280" style="position:absolute;top:0;left:0;width:100%;height:100%">
      <defs><marker id="ah" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto"><polygon points="0 0, 10 3.5, 0 7" fill="#dc3545"/></marker></defs>
      <path d="M 195 50 C 250 50, 250 230, 195 230" stroke="#dc3545" stroke-width="2" fill="none" marker-end="url(#ah)" stroke-dasharray="5,5"/>
      <path d="M 85 230 C 30 230, 30 50, 85 50" stroke="#dc3545" stroke-width="2" fill="none" marker-end="url(#ah)" stroke-dasharray="5,5"/>
    </svg>
    <div style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);background:rgba(220,53,69,0.1);border:2px solid #dc3545;border-radius:50%;width:60px;height:60px;display:flex;align-items:center;justify-content:center;font-size:1.5rem">🔄</div>
  </div>
  <div style="font-size:0.85rem;color:#807669;margin-top:0.5rem;max-width:400px;margin-left:auto;margin-right:auto"><strong style="color:#dc3545">Circular dependency:</strong> The transaction contains the signature, but the signature must be over the transaction. Solution: compute the sighash from a modified copy with the signature removed.</div>
</div>'''


def der_encoding():
    """Ch3: DER signature structure"""
    return '''<div style="margin:1.5rem 0;padding:1rem;background:#fafaf5;border:1px solid #e0ddd6;border-radius:6px;font-family:monospace;font-size:0.8rem;overflow-x:auto">
  <div style="display:flex;flex-wrap:wrap;gap:0.3rem;align-items:center;justify-content:center">
    <span style="background:#191970;color:white;padding:0.3rem 0.5rem;border-radius:3px" title="Sequence tag">30</span>
    <span style="background:#008064;color:white;padding:0.3rem 0.5rem;border-radius:3px" title="Total length">&lt;len&gt;</span>
    <span style="background:#191970;color:white;padding:0.3rem 0.5rem;border-radius:3px" title="Integer tag">02</span>
    <span style="background:#008064;color:white;padding:0.3rem 0.5rem;border-radius:3px" title="r length">&lt;rlen&gt;</span>
    <span style="background:#2962ff;color:white;padding:0.3rem 0.8rem;border-radius:3px;min-width:80px;text-align:center" title="r value (32-33 bytes)">r (32 bytes)</span>
    <span style="background:#191970;color:white;padding:0.3rem 0.5rem;border-radius:3px" title="Integer tag">02</span>
    <span style="background:#008064;color:white;padding:0.3rem 0.5rem;border-radius:3px" title="s length">&lt;slen&gt;</span>
    <span style="background:#c8a500;color:white;padding:0.3rem 0.8rem;border-radius:3px;min-width:80px;text-align:center" title="s value (32-33 bytes)">s (32 bytes)</span>
    <span style="background:#dc3545;color:white;padding:0.3rem 0.5rem;border-radius:3px;font-weight:700" title="Sighash type byte">sh</span>
  </div>
  <div style="display:flex;justify-content:center;gap:2rem;margin-top:0.8rem;font-family:sans-serif;font-size:0.72rem;color:#807669">
    <span>◆ <span style="color:#191970">sequence/integer markers</span></span>
    <span>◆ <span style="color:#008064">length fields</span></span>
    <span>◆ <span style="color:#2962ff">r component</span></span>
    <span>◆ <span style="color:#c8a500">s component</span></span>
    <span>◆ <span style="color:#dc3545">sighash byte</span></span>
  </div>
</div>'''


def hash160_pipeline():
    """Ch5: Hash160 pipeline (pubkey → SHA-256 → RIPEMD-160 → address)"""
    return '''<div style="display:flex;justify-content:center;align-items:center;gap:0.4rem;flex-wrap:wrap;margin:1.5rem 0;padding:1rem;font-size:0.82rem">
  <div style="background:rgba(25,25,112,0.06);border:2px solid #191970;border-radius:6px;padding:0.6rem 0.8rem;text-align:center">
    <div style="font-weight:700;color:#191970">Public Key</div>
    <div style="font-size:0.7rem;color:#807669">33 bytes</div>
  </div>
  <div style="color:#807669">→</div>
  <div style="background:rgba(128,0,200,0.06);border:2px solid #8000c8;border-radius:6px;padding:0.6rem 0.8rem;text-align:center">
    <div style="font-weight:700;color:#8000c8">SHA-256</div>
    <div style="font-size:0.7rem;color:#807669">32 bytes</div>
  </div>
  <div style="color:#807669">→</div>
  <div style="background:rgba(128,0,200,0.06);border:2px solid #8000c8;border-radius:6px;padding:0.6rem 0.8rem;text-align:center">
    <div style="font-weight:700;color:#8000c8">RIPEMD-160</div>
    <div style="font-size:0.7rem;color:#807669">20 bytes</div>
  </div>
  <div style="color:#807669">→</div>
  <div style="background:rgba(0,150,70,0.06);border:2px solid #009646;border-radius:6px;padding:0.6rem 0.8rem;text-align:center">
    <div style="font-weight:700;color:#009646">Version + Checksum</div>
    <div style="font-size:0.7rem;color:#807669">25 bytes</div>
  </div>
  <div style="color:#807669">→</div>
  <div style="background:rgba(247,147,26,0.1);border:2px solid #f7931a;border-radius:6px;padding:0.6rem 0.8rem;text-align:center">
    <div style="font-weight:700;color:#f7931a">Base58Check</div>
    <div style="font-size:0.7rem;color:#807669">1-address</div>
  </div>
</div>'''


def compressed_vs_uncompressed():
    """Ch4: Compressed vs uncompressed public key format"""
    return '''<div style="display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin:1.5rem 0;max-width:600px;margin-left:auto;margin-right:auto">
  <div style="border:2px solid #dc3232;border-radius:8px;padding:1rem;text-align:center;background:rgba(220,50,50,0.04)">
    <div style="font-weight:700;color:#dc3232;margin-bottom:0.5rem">Uncompressed</div>
    <div style="font-family:monospace;font-size:0.75rem;margin:0.3rem 0"><span style="color:#dc3232;font-weight:700">04</span> <span style="color:#2962ff">x (32 bytes)</span> <span style="color:#c8a500">y (32 bytes)</span></div>
    <div style="font-size:0.8rem;font-weight:600;margin-top:0.5rem">65 bytes total</div>
    <div style="font-size:0.7rem;color:#807669;margin-top:0.2rem">Used in early Bitcoin (2009–2012)</div>
  </div>
  <div style="border:2px solid #009646;border-radius:8px;padding:1rem;text-align:center;background:rgba(0,150,70,0.04)">
    <div style="font-weight:700;color:#009646;margin-bottom:0.5rem">Compressed</div>
    <div style="font-family:monospace;font-size:0.75rem;margin:0.3rem 0"><span style="color:#009646;font-weight:700">02/03</span> <span style="color:#2962ff">x (32 bytes)</span></div>
    <div style="font-size:0.8rem;font-weight:600;margin-top:0.5rem">33 bytes total</div>
    <div style="font-size:0.7rem;color:#807669;margin-top:0.2rem">02 if y is even, 03 if y is odd</div>
  </div>
</div>'''


def timelock_grid():
    """Ch15: Timelock mechanisms 2×2 grid (absolute/relative × tx-level/script-level)"""
    return '''<div style="margin:1.5rem auto;max-width:550px">
  <table style="width:100%;border-collapse:collapse;font-size:0.85rem">
    <thead>
      <tr>
        <th style="padding:0.5rem;border:1px solid #e0ddd6;background:#fafaf5"></th>
        <th style="padding:0.5rem;border:1px solid #e0ddd6;background:#fafaf5;text-align:center;color:#191970;font-weight:700">Transaction-level</th>
        <th style="padding:0.5rem;border:1px solid #e0ddd6;background:#fafaf5;text-align:center;color:#191970;font-weight:700">Script-level</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding:0.5rem;border:1px solid #e0ddd6;font-weight:700;color:#191970;background:#fafaf5">Absolute</td>
        <td style="padding:0.5rem;border:1px solid #e0ddd6;text-align:center"><code>nLockTime</code><br><span style="font-size:0.7rem;color:#807669">Block height or timestamp</span></td>
        <td style="padding:0.5rem;border:1px solid #e0ddd6;text-align:center"><code>OP_CLTV</code><br><span style="font-size:0.7rem;color:#807669">BIP 65</span></td>
      </tr>
      <tr>
        <td style="padding:0.5rem;border:1px solid #e0ddd6;font-weight:700;color:#191970;background:#fafaf5">Relative</td>
        <td style="padding:0.5rem;border:1px solid #e0ddd6;text-align:center"><code>nSequence</code><br><span style="font-size:0.7rem;color:#807669">BIP 68</span></td>
        <td style="padding:0.5rem;border:1px solid #e0ddd6;text-align:center"><code>OP_CSV</code><br><span style="font-size:0.7rem;color:#807669">BIP 112</span></td>
      </tr>
    </tbody>
  </table>
</div>'''


def nsequence_bits():
    """Ch15: BIP 68 nSequence bit layout"""
    return '''<div style="margin:1.5rem auto;max-width:600px;font-family:monospace;font-size:0.75rem">
  <div style="display:flex;border:2px solid #191970;border-radius:4px;overflow:hidden">
    <div style="background:rgba(220,50,50,0.1);border-right:1px solid #191970;padding:0.5rem;text-align:center;width:6.25%" title="Bit 31: disable flag">
      <div style="font-weight:700;color:#dc3232">31</div>
      <div style="font-size:0.6rem;color:#807669">dis</div>
    </div>
    <div style="background:#fafaf5;border-right:1px solid #e0ddd6;padding:0.5rem;text-align:center;flex:1" title="Bits 24-30: unused">
      <div style="color:#807669">30–24</div>
      <div style="font-size:0.6rem;color:#807669">unused</div>
    </div>
    <div style="background:rgba(128,0,200,0.08);border-right:1px solid #191970;padding:0.5rem;text-align:center;width:6.25%" title="Bit 22: type flag">
      <div style="font-weight:700;color:#8000c8">22</div>
      <div style="font-size:0.6rem;color:#807669">type</div>
    </div>
    <div style="background:#fafaf5;border-right:1px solid #e0ddd6;padding:0.5rem;text-align:center;width:12%" title="Bits 16-21: unused">
      <div style="color:#807669">21–16</div>
      <div style="font-size:0.6rem;color:#807669">unused</div>
    </div>
    <div style="background:rgba(41,98,255,0.08);padding:0.5rem;text-align:center;flex:2" title="Bits 0-15: value">
      <div style="font-weight:700;color:#2962ff">15–0</div>
      <div style="font-size:0.6rem;color:#807669">value (blocks or 512s intervals)</div>
    </div>
  </div>
  <div style="display:flex;justify-content:space-between;margin-top:0.5rem;font-family:sans-serif;font-size:0.7rem;color:#807669">
    <span><strong style="color:#dc3232">Bit 31=0:</strong> BIP 68 active</span>
    <span><strong style="color:#8000c8">Bit 22=0:</strong> blocks · <strong style="color:#8000c8">Bit 22=1:</strong> 512s intervals</span>
  </div>
</div>'''


def commit_reveal():
    """Ch18: Ordinals commit/reveal pattern"""
    return '''<div style="display:flex;justify-content:center;align-items:center;gap:1rem;flex-wrap:wrap;margin:1.5rem 0;padding:1rem">
  <div style="border:2px solid #191970;border-radius:8px;padding:1rem;text-align:center;min-width:180px;background:rgba(25,25,112,0.04)">
    <div style="font-weight:700;color:#191970;font-size:0.95rem">Commit TX</div>
    <div style="font-size:0.75rem;color:#807669;margin-top:0.3rem">P2WPKH → P2TR</div>
    <div style="font-size:0.7rem;color:#807669;margin-top:0.2rem">Output commits to script</div>
    <div style="font-size:0.7rem;color:#807669">containing the inscription</div>
    <div style="font-size:0.65rem;color:#008064;margin-top:0.3rem">Small tx, no content visible</div>
  </div>
  <div style="text-align:center">
    <div style="font-size:2rem">→</div>
    <div style="font-size:0.65rem;color:#807669">spends</div>
  </div>
  <div style="border:2px solid #f7931a;border-radius:8px;padding:1rem;text-align:center;min-width:180px;background:rgba(247,147,26,0.06)">
    <div style="font-weight:700;color:#f7931a;font-size:0.95rem">Reveal TX</div>
    <div style="font-size:0.75rem;color:#807669;margin-top:0.3rem">P2TR script path spend</div>
    <div style="font-size:0.7rem;color:#807669;margin-top:0.2rem">Witness contains envelope:</div>
    <div style="font-family:monospace;font-size:0.65rem;color:#e68214;margin-top:0.2rem">OP_FALSE OP_IF</div>
    <div style="font-family:monospace;font-size:0.65rem;color:#e68214">&nbsp;&nbsp;content_type + data</div>
    <div style="font-family:monospace;font-size:0.65rem;color:#e68214">OP_ENDIF</div>
    <div style="font-size:0.65rem;color:#008064;margin-top:0.3rem">~92% witness data</div>
  </div>
</div>'''


def script_as_predicate():
    """Ch2: Script as a Boolean predicate (puzzle/solution model)"""
    return '''<div style="display:flex;justify-content:center;align-items:center;gap:1rem;flex-wrap:wrap;margin:1.5rem 0;padding:1rem">
  <div style="border:2px solid #e68214;border-radius:8px;padding:1rem 1.5rem;text-align:center;background:rgba(230,130,20,0.05)">
    <div style="font-size:1.5rem">🔑</div>
    <div style="font-weight:700;color:#e68214">scriptSig</div>
    <div style="font-size:0.78rem;color:#807669">The solution<br>(provided by spender)</div>
  </div>
  <div style="font-size:1.5rem;color:#807669">+</div>
  <div style="border:2px solid #50a000;border-radius:8px;padding:1rem 1.5rem;text-align:center;background:rgba(80,160,0,0.05)">
    <div style="font-size:1.5rem">🔒</div>
    <div style="font-weight:700;color:#50a000">scriptPubKey</div>
    <div style="font-size:0.78rem;color:#807669">The puzzle<br>(defined by receiver)</div>
  </div>
  <div style="font-size:1.5rem;color:#807669">=</div>
  <div style="border:2px solid #28a745;border-radius:8px;padding:1rem 1.5rem;text-align:center;background:rgba(40,167,69,0.08)">
    <div style="font-size:1.5rem">✓</div>
    <div style="font-weight:700;color:#28a745">TRUE</div>
    <div style="font-size:0.78rem;color:#807669">Transaction valid<br>(coins can move)</div>
  </div>
</div>'''


def script_evolution():
    """Ch2: Evolution of script types P2PK → P2PKH → P2SH → SegWit"""
    return '''<div style="display:flex;justify-content:center;align-items:flex-start;gap:0.4rem;flex-wrap:wrap;margin:1.5rem 0;padding:1rem;font-size:0.82rem">
  <div style="border:2px solid #2962ff;border-radius:6px;padding:0.6rem;text-align:center;min-width:100px;background:rgba(41,98,255,0.04)">
    <div style="font-weight:700;color:#2962ff;font-size:0.85rem">P2PK</div>
    <div style="font-size:0.65rem;color:#807669">2009</div>
    <div style="font-size:0.65rem;color:#807669">Raw pubkey<br>67-byte output</div>
  </div>
  <div style="color:#807669;padding-top:1rem">→</div>
  <div style="border:2px solid #dc3232;border-radius:6px;padding:0.6rem;text-align:center;min-width:100px;background:rgba(220,50,50,0.04)">
    <div style="font-weight:700;color:#dc3232;font-size:0.85rem">P2PKH</div>
    <div style="font-size:0.65rem;color:#807669">2009</div>
    <div style="font-size:0.65rem;color:#807669">Hash of pubkey<br>25-byte output</div>
  </div>
  <div style="color:#807669;padding-top:1rem">→</div>
  <div style="border:2px solid #009646;border-radius:6px;padding:0.6rem;text-align:center;min-width:100px;background:rgba(0,150,70,0.04)">
    <div style="font-weight:700;color:#009646;font-size:0.85rem">P2SH</div>
    <div style="font-size:0.65rem;color:#807669">BIP 16 (2012)</div>
    <div style="font-size:0.65rem;color:#807669">Hash of script<br>23-byte output</div>
  </div>
  <div style="color:#807669;padding-top:1rem">→</div>
  <div style="border:2px solid #8000c8;border-radius:6px;padding:0.6rem;text-align:center;min-width:100px;background:rgba(128,0,200,0.04)">
    <div style="font-weight:700;color:#8000c8;font-size:0.85rem">SegWit</div>
    <div style="font-size:0.65rem;color:#807669">BIP 141 (2017)</div>
    <div style="font-size:0.65rem;color:#807669">Witness separated<br>Weight discount</div>
  </div>
  <div style="color:#807669;padding-top:1rem">→</div>
  <div style="border:2px solid #f7931a;border-radius:6px;padding:0.6rem;text-align:center;min-width:100px;background:rgba(247,147,26,0.04)">
    <div style="font-weight:700;color:#f7931a;font-size:0.85rem">Taproot</div>
    <div style="font-size:0.65rem;color:#807669">BIP 341 (2021)</div>
    <div style="font-size:0.65rem;color:#807669">Schnorr + MAST<br>Key/script path</div>
  </div>
</div>'''


def xonly_pubkey():
    """Ch11: x-only pubkey — even y convention"""
    return '''<div style="margin:1.5rem auto;max-width:500px;text-align:center">
  <div style="display:inline-grid;grid-template-columns:auto 1fr;gap:0.5rem 1rem;text-align:left;font-size:0.85rem;background:#fafaf5;padding:1.2rem;border-radius:6px;border:1px solid #e0ddd6">
    <div style="font-weight:700;color:#dc3232">Traditional (33 bytes):</div>
    <div style="font-family:monospace;font-size:0.8rem"><span style="color:#009646;font-weight:700">02</span> or <span style="color:#dc3232;font-weight:700">03</span> + <span style="color:#2962ff">x</span> (32 bytes)</div>
    <div style="font-weight:700;color:#f7931a">Taproot (32 bytes):</div>
    <div style="font-family:monospace;font-size:0.8rem"><span style="color:#2962ff">x only</span> (32 bytes) — y is always even</div>
  </div>
  <div style="font-size:0.78rem;color:#807669;margin-top:0.5rem">If the natural y is odd, negate the private key: <em>d → n − d</em></div>
</div>'''


def keypath_spending():
    """Ch11: Key path spending flow"""
    return '''<div style="display:flex;justify-content:center;align-items:center;gap:0.6rem;flex-wrap:wrap;margin:1.5rem 0;padding:1rem;font-size:0.85rem">
  <div style="border:2px solid #191970;border-radius:6px;padding:0.7rem;text-align:center;min-width:120px">
    <div style="font-weight:700;color:#191970">Witness</div>
    <div style="font-size:0.75rem;color:#807669">1 item: 64-byte<br>Schnorr signature</div>
  </div>
  <div style="color:#807669">→</div>
  <div style="border:2px solid #f7931a;border-radius:6px;padding:0.7rem;text-align:center;min-width:120px">
    <div style="font-weight:700;color:#f7931a">Verify against<br>output key Q</div>
    <div style="font-size:0.75rem;color:#807669">No pubkey in witness<br>Q is in the scriptPubKey</div>
  </div>
  <div style="color:#807669">→</div>
  <div style="border:2px solid #28a745;border-radius:6px;padding:0.7rem;text-align:center;min-width:100px">
    <div style="font-size:1.2rem">✓</div>
    <div style="font-weight:700;color:#28a745">Valid</div>
  </div>
</div>'''


def tweaked_key():
    """Ch11: Tweaked key Q = P + tG"""
    return '''<div style="margin:1.5rem auto;max-width:550px;background:#fafaf5;border:1px solid #e0ddd6;border-radius:6px;padding:1.2rem;text-align:center">
  <div style="font-family:monospace;font-size:1rem;color:#191970;font-weight:700;margin-bottom:0.8rem">Q = P + t·G</div>
  <div style="display:flex;justify-content:center;gap:1.5rem;font-size:0.82rem">
    <div><strong style="color:#2962ff">P</strong><br><span style="color:#807669">Internal key<br>(signer's actual key)</span></div>
    <div><strong style="color:#f7931a">t</strong><br><span style="color:#807669">TapTweak hash<br>of P and Merkle root</span></div>
    <div><strong style="color:#009646">G</strong><br><span style="color:#807669">Generator point<br>(secp256k1)</span></div>
    <div><strong style="color:#8000c8">Q</strong><br><span style="color:#807669">Output key<br>(what's on-chain)</span></div>
  </div>
  <div style="font-size:0.75rem;color:#807669;margin-top:0.8rem">If no scripts: t = tagged_hash("TapTweak", P<sub>x</sub>)<br>With scripts: t = tagged_hash("TapTweak", P<sub>x</sub> ‖ merkle_root)</div>
</div>'''


def tapscript_merkle_tree():
    """Ch12: Taproot Merkle tree of scripts"""
    return '''<div style="text-align:center;margin:1.5rem 0;padding:1rem">
  <div style="display:inline-block;font-size:0.82rem">
    <div style="margin-bottom:0.5rem"><span style="background:#8000c8;color:white;padding:0.3rem 0.8rem;border-radius:4px;font-weight:700">Merkle Root</span></div>
    <div style="display:flex;justify-content:center;gap:3rem;margin:0.5rem 0">
      <span style="color:#807669;font-size:1.2rem">╱</span>
      <span style="color:#807669;font-size:1.2rem">╲</span>
    </div>
    <div style="display:flex;gap:2rem;justify-content:center">
      <div><span style="background:#191970;color:white;padding:0.25rem 0.6rem;border-radius:4px;font-size:0.8rem">TapBranch</span></div>
      <div><span style="background:#009646;color:white;padding:0.25rem 0.6rem;border-radius:4px;font-size:0.8rem">Leaf C</span><br><span style="font-size:0.7rem;color:#807669">2-of-3 recovery</span></div>
    </div>
    <div style="display:flex;justify-content:center;gap:3rem;margin:0.3rem 0;margin-right:4rem">
      <span style="color:#807669;font-size:1.2rem">╱</span>
      <span style="color:#807669;font-size:1.2rem">╲</span>
    </div>
    <div style="display:flex;gap:2rem;justify-content:center;margin-right:4rem">
      <div><span style="background:#f7931a;color:white;padding:0.25rem 0.6rem;border-radius:4px;font-size:0.8rem">Leaf A</span><br><span style="font-size:0.7rem;color:#807669">Alice after 30 days</span></div>
      <div><span style="background:#2962ff;color:white;padding:0.25rem 0.6rem;border-radius:4px;font-size:0.8rem">Leaf B</span><br><span style="font-size:0.7rem;color:#807669">Bob after 90 days</span></div>
    </div>
  </div>
  <div style="font-size:0.75rem;color:#807669;margin-top:0.8rem">Most likely fallback closest to root → shorter control block → fewer bytes</div>
</div>'''


def p2pk_flow():
    """Ch4: P2PK script flow (simple)"""
    return '''<div style="display:flex;justify-content:center;align-items:center;gap:0.5rem;margin:1.5rem 0;padding:1rem;font-family:monospace;font-size:0.82rem;flex-wrap:wrap">
  <div style="background:rgba(230,130,20,0.08);border:1px solid #e68214;border-radius:4px;padding:0.5rem 0.8rem;text-align:center">
    <div style="font-size:0.7rem;color:#807669;font-family:sans-serif">scriptSig</div>
    <div style="color:#e68214">&lt;sig&gt;</div>
  </div>
  <div style="color:#807669">+</div>
  <div style="background:rgba(80,160,0,0.06);border:1px solid #50a000;border-radius:4px;padding:0.5rem 0.8rem;text-align:center">
    <div style="font-size:0.7rem;color:#807669;font-family:sans-serif">scriptPubKey</div>
    <div style="color:#50a000">&lt;pubkey&gt; OP_CHECKSIG</div>
  </div>
  <div style="color:#807669">→</div>
  <div style="background:rgba(40,167,69,0.08);border:1px solid #28a745;border-radius:4px;padding:0.5rem 0.8rem;font-weight:700;color:#28a745">TRUE</div>
</div>'''


def inscription_reveal():
    """Ch18: Inscription reveal in witness"""
    return '''<div style="margin:1.5rem auto;max-width:450px;background:#fafaf5;border:1px solid #e0ddd6;border-radius:6px;padding:1rem;font-family:monospace;font-size:0.78rem">
  <div style="font-family:sans-serif;font-weight:700;color:#191970;font-size:0.85rem;margin-bottom:0.6rem">Reveal Transaction Witness Stack</div>
  <div style="padding:0.3rem 0;color:#e68214">Item 0: &lt;Schnorr signature&gt; <span style="color:#807669;font-family:sans-serif;font-size:0.7rem">64 bytes</span></div>
  <div style="padding:0.3rem 0;border:1px solid #f7931a;border-radius:4px;padding:0.5rem;margin:0.3rem 0;background:rgba(247,147,26,0.04)">
    <div style="color:#807669;font-family:sans-serif;font-size:0.7rem;margin-bottom:0.3rem">Item 1: Tapscript (the envelope)</div>
    <div style="color:#50a000">OP_FALSE OP_IF</div>
    <div style="color:#2962ff;padding-left:1rem">OP_PUSH "ord"</div>
    <div style="color:#2962ff;padding-left:1rem">OP_PUSH 01 <span style="color:#807669;font-family:sans-serif">← content type tag</span></div>
    <div style="color:#2962ff;padding-left:1rem">OP_PUSH "image/png"</div>
    <div style="color:#2962ff;padding-left:1rem">OP_PUSH 00 <span style="color:#807669;font-family:sans-serif">← data separator</span></div>
    <div style="color:#8000c8;padding-left:1rem">OP_PUSHDATA2 &lt;image data...&gt;</div>
    <div style="color:#50a000">OP_ENDIF</div>
  </div>
  <div style="padding:0.3rem 0;color:#191970">Item 2: &lt;control block&gt; <span style="color:#807669;font-family:sans-serif;font-size:0.7rem">33+ bytes</span></div>
</div>'''


# Map diagram functions to chapter placeholder OCCURRENCE numbers (1-indexed)
# After converter fix: only real TikZ diagrams produce placeholders
DIAGRAM_FUNCTIONS = {
    # Ch1: D5 Complete Map is occurrence 1 (D4 four-fields was injected by converter rework as centered content)
    ("ch01.html", 1): tx_four_fields,  # Actually the Complete Map — let's use four_fields as it's the structural one
    # Ch2: 4 placeholders
    ("ch02.html", 1): script_eval_model,     # Step-by-step execution stack trace
    ("ch02.html", 2): script_as_predicate,   # Script as predicate
    ("ch02.html", 3): script_evolution,       # P2PK → P2PKH → P2SH → SegWit evolution
    # Ch4: 2 placeholders
    ("ch04.html", 1): p2pk_flow,              # P2PK script flow
    ("ch04.html", 2): compressed_vs_uncompressed,  # Compressed vs uncompressed
    # Ch5: 2 placeholders
    ("ch05.html", 1): hash160_pipeline,       # Hash160 pipeline
    ("ch05.html", 2): None,                   # Cost comparison (complex table-diagram, skip)
    # Ch11: 3 placeholders
    ("ch11.html", 1): xonly_pubkey,           # x-only pubkey
    ("ch11.html", 2): keypath_spending,       # Key path spending
    ("ch11.html", 3): tweaked_key,            # Tweaked key Q = P + tG
    # Ch12: 4 placeholders
    ("ch12.html", 1): None,                   # TapLeaf hash computation (complex)
    ("ch12.html", 2): None,                   # Control block verification (complex)
    ("ch12.html", 3): tapscript_merkle_tree,  # Merkle tree of scripts
    ("ch12.html", 4): None,                   # Probability-weighted tree (complex)
    # Ch15: 1 placeholder
    ("ch15.html", 1): nsequence_bits,         # BIP 68 nSequence bit layout
    # Ch18: 1 placeholder
    ("ch18.html", 1): inscription_reveal,     # Inscription reveal witness
}

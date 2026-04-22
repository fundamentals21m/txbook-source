#!/bin/bash
# rebuild-all.sh — Full rebuild pipeline for txbook.magicinternetmath.com
# Rebuilds all auto-generated chapters, injects specimens/diagrams/tools, deploys.
# DOES NOT TOUCH ch03.html (frozen — hand-edited with KaTeX)

set -e

# ╔══════════════════════════════════════════════════════════════╗
# ║  WARNING: Do NOT edit files in ~/Claude/txbook/ directly.   ║
# ║  That directory is OUTPUT ONLY. Edit source files here in   ║
# ║  the web/ directory, then run this script to deploy.        ║
# ║  As of 2026-04-21, git tracks source. Deploy is ephemeral. ║
# ╚══════════════════════════════════════════════════════════════╝

WEB="$(cd "$(dirname "$0")/.." && pwd)"
TEX="$WEB/../bitcoin-transactions.tex"
PY="$WEB/build/tex2html.py"
DST="/Users/brianhirschfield/Claude/txbook"

echo "=== Step 1: Rebuild chapters from LaTeX ==="
cd "$WEB"

python3 "$PY" "$TEX" 467 1234 ch01.html 1 "The Raw Transaction" "Part I · Foundations"
python3 "$PY" "$TEX" 1234 2226 ch02.html 2 "The Script Machine" "Part I · Foundations"
# SKIP ch03 — FROZEN, hand-edited with KaTeX
python3 "$PY" "$TEX" 3436 4102 ch04.html 4 "Pay to Public Key (P2PK)" "Part II · The Classic Era"
python3 "$PY" "$TEX" 4102 4796 ch05.html 5 "Pay to Public Key Hash (P2PKH)" "Part II · The Classic Era"
python3 "$PY" "$TEX" 4796 5201 ch06.html 6 "Pay to Script Hash (P2SH)" "Part II · The Classic Era"
python3 "$PY" "$TEX" 5201 5704 ch07.html 7 "Multisig" "Part II · The Classic Era"
python3 "$PY" "$TEX" 5763 6187 ch08.html 8 "Segregated Witness" "Part III · The SegWit Revolution"
python3 "$PY" "$TEX" 6187 6669 ch09.html 9 "P2WPKH: Native SegWit" "Part III · The SegWit Revolution"
python3 "$PY" "$TEX" 6669 7421 ch10.html 10 "P2WSH: SegWit Script Hash" "Part III · The SegWit Revolution"
python3 "$PY" "$TEX" 7491 8179 ch11.html 11 "Taproot: P2TR and Schnorr Signatures" "Part IV · The Taproot Era"
python3 "$PY" "$TEX" 8179 8918 ch12.html 12 "Tapscript: The Script Path" "Part IV · The Taproot Era"
python3 "$PY" "$TEX" 8999 9411 ch13.html 13 "The Coinbase Transaction" "Part V · Special Transactions"
python3 "$PY" "$TEX" 9411 9825 ch14.html 14 "OP_RETURN: Data on the Blockchain" "Part V · Special Transactions"
python3 "$PY" "$TEX" 9825 10264 ch15.html 15 "Timelocks: Programming in Time" "Part V · Special Transactions"
python3 "$PY" "$TEX" 10264 10617 ch16.html 16 "RBF and CPFP" "Part V · Special Transactions"
python3 "$PY" "$TEX" 10650 10999 ch17.html 17 "Lightning Network" "Part VI · Protocol Layer"
python3 "$PY" "$TEX" 10999 11439 ch18.html 18 "Ordinals and Inscriptions" "Part VI · Protocol Layer"
python3 "$PY" "$TEX" 11439 11804 ch19.html 19 "Runes" "Part VI · Protocol Layer"
python3 "$PY" "$TEX" 266 419 frontmatter.html 0 "Preface" "Front Matter"
python3 "$PY" "$TEX" 11838 12054 appA.html 20 "Complete Opcode Reference" "Appendices"
python3 "$PY" "$TEX" 12054 12226 appB.html 21 "Transaction Size Calculator" "Appendices"
python3 "$PY" "$TEX" 12226 12410 appC.html 22 "Hex Parsing Cheat Sheet" "Appendices"
python3 "$PY" "$TEX" 12410 13382 appD.html 23 "Rust Implementations" "Appendices"

echo "=== Step 2: Inject diagrams ==="
python3 build/inject-images.py

echo "=== Step 3: Inject specimens ==="
python3 -c "
import re
specimens = {
    'ch01.html': 'block170', 'ch05.html': 'p2pkh_100k',
    'ch06.html': 'p2sh_450k', 'ch08.html': 'segwit_481k',
    'ch09.html': 'p2wpkh_600k', 'ch10.html': 'p2wsh_multisig',
    'ch11.html': 'taproot_709k', 'ch12.html': 'tapscript_709k',
    'ch13.html': 'coinbase_840k', 'ch14.html': 'opreturn_308k',
}
for ch, spec in specimens.items():
    with open(ch) as f: text = f.read()
    m = re.search(r'<div class=\"box hexbox\">.*?</div>', text, re.DOTALL)
    if m:
        text = text[:m.start()] + f'<div class=\"specimen-hex\" data-specimen=\"{spec}\"></div>' + text[m.end():]
    if 'specimen-hex.js' not in text:
        text = text.replace('</body>', '<script src=\"tools/specimen-hex.js\"></script>\n</body>')
    with open(ch, 'w') as f: f.write(text)

# Ch4 after heading
with open('ch04.html') as f: text = f.read()
if 'specimen-hex' not in text:
    idx = text.find('Block 170 Revisited')
    if idx > 0:
        h = text.find('</h3>', idx) + 5
        text = text[:h] + '\n<div class=\"specimen-hex\" data-specimen=\"block170\"></div>\n' + text[h:]
        if 'specimen-hex.js' not in text:
            text = text.replace('</body>', '<script src=\"tools/specimen-hex.js\"></script>\n</body>')
        with open('ch04.html', 'w') as f: f.write(text)

for ch, spec, heading in [('ch18.html','inscription_reveal','Specimen: Inscription'),('ch19.html','runes_840k','Specimen: Block 840')]:
    with open(ch) as f: text = f.read()
    if 'specimen-hex' not in text:
        idx = text.find(heading)
        if idx > 0:
            h = text.find('</h2>', idx) + 5
            text = text[:h] + f'\n<div class=\"specimen-hex\" data-specimen=\"{spec}\"></div>\n' + text[h:]
            if 'specimen-hex.js' not in text:
                text = text.replace('</body>', '<script src=\"tools/specimen-hex.js\"></script>\n</body>')
            with open(ch, 'w') as f: f.write(text)
"

echo "=== Step 4: Add home buttons ==="
python3 -c "
import re, os
for fname in os.listdir('.'):
    if not fname.endswith('.html') or fname in ('index.html', 'home.html', 'ch03.html'):
        continue
    with open(fname) as f: text = f.read()
    if '🏠' not in text and '<nav>' in text:
        text = re.sub(r'(<nav[^>]*>)\s*(<a href=\"ch01)', r'\1<a href=\"index.html\" title=\"Home\" style=\"font-size:1rem\">🏠</a>\2', text)
        with open(fname, 'w') as f: f.write(text)
"

echo "=== Step 5: Inject tools ==="
python3 -c "
import re
tools = [
    ('ch02.html', 'tools/script-vm.html', 'Script VM', 'Beyond P2PK'),
    ('ch05.html', 'tools/address-pipeline.html', 'Address Pipeline', 'Base58Check'),
    ('ch08.html', 'tools/weight-lab.html', 'Weight Lab', 'Weight and Virtual Size'),
    ('ch15.html', 'tools/timelock-decoder.html', 'Timelock Decoder', 'Timelocks: Programming'),
    ('ch19.html', 'tools/runestone-decoder.html', 'Runestone Decoder', 'The Runestone'),
]
for ch, tool, name, heading in tools:
    with open(ch) as f: text = f.read()
    if tool in text: continue
    idx = text.find(heading)
    if idx < 0: continue
    p_end = text.find('</p>', idx)
    if p_end < 0: continue
    iframe = f'<div class=\"demo-container\" style=\"border-color:var(--midnight);margin:1.5rem -1.5rem\"><div class=\"demo-label\" style=\"background:var(--midnight)\"><span class=\"icon\">🔧</span> Interactive: {name}</div><iframe src=\"{tool}\" title=\"{name}\" loading=\"lazy\" style=\"width:100%;min-height:650px;border:none\"></iframe></div>'
    text = text[:p_end+4] + iframe + text[p_end+4:]
    with open(ch, 'w') as f: f.write(text)
"

echo "=== Step 6: Inject remaining diagrams ==="
python3 /tmp/remaining_diagrams.py 2>/dev/null || echo "(remaining_diagrams.py not found, skipping)"

echo "=== Step 7: Fix LaTeX artifacts ==="
python3 -c "
import re, os
for fname in os.listdir('.'):
    if not fname.endswith('.html') or fname == 'ch03.html':
        continue
    with open(fname) as f: text = f.read()
    orig = text
    text = re.sub(r'\s*\[\d+pt\]\s*', ' ', text)
    text = text.replace(' &amp;= ', ' = ')
    text = text.replace(' &= ', ' = ')
    text = re.sub(r'Section\s+sec:[a-z-]+', 'the relevant section', text)
    text = text.replace('Damgard ', 'Damgård ')
    text = text.replace('Damgard,', 'Damgård,')
    text = text.replace('var(–bitcoin)', 'var(--bitcoin)')
    if text != orig:
        with open(fname, 'w') as f: f.write(text)
"

echo "=== Step 8: Copy to deploy dir (skip ch03, home, index) ==="
# Auto-generated chapters
for f in ch01.html ch02.html ch04.html ch05.html ch06.html ch07.html ch08.html ch09.html ch10.html ch11.html ch12.html ch13.html ch14.html ch15.html ch16.html ch17.html ch18.html ch19.html frontmatter.html appA.html appB.html appC.html appD.html style.css; do
    cp "$WEB/$f" "$DST/$f"
done
# Deploy-only pages (hand-edited, not from converter)
for f in ch03.html ch03-tools.html ch20.html twitter-thread-pruning.html; do
    cp "$WEB/$f" "$DST/$f"
done
# All tools + shared assets
cp -r "$WEB/tools/"* "$DST/tools/"
mkdir -p "$DST/images"
cp -r "$WEB/images/"* "$DST/images/" 2>/dev/null || true

echo "=== Step 9: Verify ==="
PLACEHOLDERS=$(grep -rl 'coming soon\|see PDF' "$DST"/ch*.html "$DST"/app*.html "$DST"/frontmatter.html 2>/dev/null | wc -l)
LATEX_ARTIFACTS=$(grep -rl '&=\|\[.pt\]\|sec:[a-z]' "$DST"/ch*.html "$DST"/app*.html 2>/dev/null | grep -v ch03 | wc -l)
echo "  Placeholder files: $PLACEHOLDERS (should be 0)"
echo "  LaTeX artifact files: $LATEX_ARTIFACTS (should be 0)"

echo "=== Done. Run 'cd $DST && vercel --yes --prod --force' to deploy ==="

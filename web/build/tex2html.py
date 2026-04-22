#!/usr/bin/env python3
"""Convert LaTeX chapter content to HTML for the web edition.
Usage: python3 tex2html.py <input.tex> <start_line> <end_line> <output.html> <chapter_num> <chapter_title> <part_name>
"""
import sys, re, html

def tex2html(tex_lines, chapter_num=0):
    """Convert LaTeX source lines to HTML body content."""
    out = []
    in_verbatim = False
    in_enumerate = False
    in_itemize = False
    in_lstlisting = False
    in_tcolorbox = None  # type of box
    box_title = ''
    verbatim_buf = []
    enum_counter = 0
    section_counter = 0
    subsection_counter = 0
    
    i = 0
    while i < len(tex_lines):
        line = tex_lines[i].rstrip()
        
        # Skip pure LaTeX commands we don't need
        if line.startswith('\\label{') or line.startswith('\\clearpage') or line.startswith('\\medskip') or line.startswith('\\smallskip') or line.startswith('\\noindent'):
            i += 1
            continue
        
        # Verbatim blocks
        if '\\begin{verbatim}' in line:
            in_verbatim = True
            verbatim_buf = []
            i += 1
            continue
        if '\\end{verbatim}' in line:
            in_verbatim = False
            out.append('<pre>' + html.escape('\n'.join(verbatim_buf)) + '</pre>')
            i += 1
            continue
        if in_verbatim:
            verbatim_buf.append(line)
            i += 1
            continue
            
        # lstlisting blocks
        if '\\begin{lstlisting}' in line:
            in_lstlisting = True
            verbatim_buf = []
            i += 1
            continue
        if '\\end{lstlisting}' in line:
            in_lstlisting = False
            out.append('<pre>' + html.escape('\n'.join(verbatim_buf)) + '</pre>')
            i += 1
            continue
        if in_lstlisting:
            verbatim_buf.append(line)
            i += 1
            continue
        
        # tcolorbox environments
        box_match = re.match(r'\\begin\{(hexbox|parsebox|scriptbox|insightbox|warningbox|historybox)\}(?:\[title=\{([^}]*)\}\])?', line)
        if box_match:
            box_type = box_match.group(1)
            box_title = box_match.group(2) or ''
            box_cls = {'hexbox':'hexbox','parsebox':'parsebox','scriptbox':'parsebox',
                       'insightbox':'insight','warningbox':'warning','historybox':'history'}.get(box_type, 'insight')
            out.append(f'<div class="box {box_cls}">')
            if box_title:
                out.append(f'<div class="box-title">{convert_inline(box_title)}</div>')
            in_tcolorbox = box_type
            i += 1
            continue
        if in_tcolorbox and re.match(r'\\end\{' + re.escape(in_tcolorbox) + r'\}', line):
            out.append('</div>')
            in_tcolorbox = None
            i += 1
            continue
        
        # Chapter heading
        ch_match = re.match(r'\\chapter\{(.+?)\}', line)
        if ch_match:
            title = convert_inline(ch_match.group(1))
            out.append(f'<h1>{title}</h1>')
            i += 1
            continue
            
        # Section
        sec_match = re.match(r'\\section\{(.+?)\}', line)
        if sec_match:
            section_counter += 1
            subsection_counter = 0
            title = convert_inline(sec_match.group(1))
            sec_id = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-')
            num = f'{chapter_num}.{section_counter}' if chapter_num > 0 else ''
            num_html = f'<span style="color:var(--warm-gray,#807669);margin-right:0.4em">{num}</span>' if num else ''
            out.append(f'<h2 id="{sec_id}">{num_html}{title}</h2>')
            i += 1
            continue
        
        # Subsection
        subsec_match = re.match(r'\\subsection\*?\{(.+?)\}', line)
        if subsec_match:
            starred = '*' in line.split('{')[0]
            if not starred:
                subsection_counter += 1
            title = convert_inline(subsec_match.group(1))
            num = f'{chapter_num}.{section_counter}.{subsection_counter}' if chapter_num > 0 and not starred else ''
            num_html = f'<span style="color:var(--warm-gray,#807669);margin-right:0.4em">{num}</span>' if num else ''
            out.append(f'<h3>{num_html}{title}</h3>')
            i += 1
            continue
            
        # Subsubsection
        subsubsec_match = re.match(r'\\subsubsection\*?\{(.+?)\}', line)
        if subsubsec_match:
            title = convert_inline(subsubsec_match.group(1))
            out.append(f'<h4>{title}</h4>')
            i += 1
            continue
        
        # Epigraph
        epigraph_match = re.match(r"\\epigraph\{(.+?)\}\{(.+?)\}", line)
        if epigraph_match:
            quote = convert_inline(epigraph_match.group(1))
            source = convert_inline(epigraph_match.group(2))
            out.append(f'<div class="epigraph">{quote}<span class="source">{source}</span></div>')
            i += 1
            continue
            
        # Lettrine
        lettrine_match = re.match(r'\\lettrine(?:\[.*?\])?\{(.)\}\{(.+?)\}(.*)$', line)
        if lettrine_match:
            first = lettrine_match.group(1)
            rest = lettrine_match.group(2) + lettrine_match.group(3)
            out.append(f'<p class="lettrine">{first}{convert_inline(rest)}</p>')
            i += 1
            # Collect continuation lines until blank line
            while i < len(tex_lines) and tex_lines[i].strip():
                out[-1] = out[-1][:-4] + ' ' + convert_inline(tex_lines[i].strip()) + '</p>'
                i += 1
            continue
        
        # Enumerate
        if '\\begin{enumerate}' in line:
            label_match = re.search(r'label=([^]]+)', line)
            in_enumerate = True
            enum_counter = 0
            out.append('<ol>')
            i += 1
            continue
        if '\\end{enumerate}' in line:
            in_enumerate = False
            out.append('</ol>')
            i += 1
            continue
            
        # Itemize
        if '\\begin{itemize}' in line:
            in_itemize = True
            out.append('<ul>')
            i += 1
            continue
        if '\\end{itemize}' in line:
            in_itemize = False
            out.append('</ul>')
            i += 1
            continue
        
        # Items
        if line.strip().startswith('\\item'):
            # Check for description item: \item[label] content
            desc_match = re.match(r'\\item\[(.+?)\]\s*(.*)', line.strip())
            if desc_match:
                dt_text = convert_inline(desc_match.group(1))
                dd_text = convert_inline(desc_match.group(2))
                i += 1
                while i < len(tex_lines) and tex_lines[i].strip() and not tex_lines[i].strip().startswith('\\item') and not tex_lines[i].strip().startswith('\\end{'):
                    dd_text += ' ' + convert_inline(tex_lines[i].strip())
                    i += 1
                out.append(f'<dt>{dt_text}</dt>')
                out.append(f'<dd>{dd_text}</dd>')
            else:
                content = re.sub(r'^\\item\s*', '', line.strip())
                out.append(f'<li>{convert_inline(content)}')
                i += 1
                while i < len(tex_lines) and tex_lines[i].strip() and not tex_lines[i].strip().startswith('\\item') and not tex_lines[i].strip().startswith('\\end{'):
                    out[-1] += ' ' + convert_inline(tex_lines[i].strip())
                    i += 1
                out[-1] += '</li>'
            continue
        
        # TikZ diagrams → placeholder
        if '\\begin{tikzpicture}' in line:
            depth = 1
            i += 1
            while i < len(tex_lines) and depth > 0:
                if '\\begin{tikzpicture}' in tex_lines[i]: depth += 1
                if '\\end{tikzpicture}' in tex_lines[i]: depth -= 1
                i += 1
            out.append('<p><em>[Diagram — see PDF edition]</em></p>')
            continue
        
        # Center blocks → peek inside to decide handling
        if '\\begin{center}' in line:
            # Collect the center block content
            center_lines = []
            depth = 1
            i += 1
            while i < len(tex_lines) and depth > 0:
                if '\\begin{center}' in tex_lines[i]: depth += 1
                if '\\end{center}' in tex_lines[i]: depth -= 1
                if depth > 0: center_lines.append(tex_lines[i])
                i += 1
            center_text = '\n'.join(center_lines)
            
            if '\\begin{tikzpicture}' in center_text:
                # TikZ inside center → diagram placeholder
                out.append('<p><em>[Diagram — see PDF edition]</em></p>')
            elif '\\begin{tabular' in center_text or '\\begin{longtable}' in center_text:
                # Table inside center → try to convert the table content
                # For now pass it through as text (tables handled separately)
                for cl in center_lines:
                    stripped = cl.strip()
                    if stripped and not stripped.startswith('\\begin{') and not stripped.startswith('\\end{') and not stripped.startswith('\\renewcommand') and not stripped.startswith('\\hline'):
                        if '&' in stripped and '\\\\' in stripped:
                            # Table row — convert to simple text
                            cells = stripped.replace('\\\\', '').split('&')
                            cells = [convert_inline(c.strip()) for c in cells]
                            out.append('<p>' + ' | '.join(cells) + '</p>')
            elif '\\begin{minipage}' in center_text:
                # Minipage (usually pull quotes) → extract text
                for cl in center_lines:
                    stripped = cl.strip()
                    if stripped and not stripped.startswith('\\') and not stripped.startswith('{'):
                        out.append(f'<blockquote style="text-align:center;font-style:italic;color:#807669;margin:1rem 2rem">{convert_inline(stripped)}</blockquote>')
            else:
                # Other centered content → pass through as centered text
                for cl in center_lines:
                    stripped = cl.strip()
                    if stripped and not stripped.startswith('\\begin') and not stripped.startswith('\\end') and not stripped.startswith('\\renewcommand'):
                        text = convert_inline(stripped)
                        if text.strip():
                            out.append(f'<p style="text-align:center">{text}</p>')
            continue
        
        # Tables — convert to HTML
        if '\\begin{tabular' in line or '\\begin{longtable}' in line:
            table_lines = []
            depth = 1
            i += 1
            while i < len(tex_lines) and depth > 0:
                if '\\begin{tabular' in tex_lines[i] or '\\begin{longtable}' in tex_lines[i]:
                    depth += 1
                if '\\end{tabular' in tex_lines[i] or '\\end{longtable}' in tex_lines[i]:
                    depth -= 1
                if depth > 0:
                    table_lines.append(tex_lines[i])
                i += 1
            # Parse table rows
            out.append('<table>')
            is_header = True
            for tl in table_lines:
                tl = tl.strip()
                if not tl or tl.startswith('\\hline') or tl.startswith('\\toprule') or tl.startswith('\\midrule') or tl.startswith('\\bottomrule'):
                    if tl.startswith('\\hline') or tl.startswith('\\midrule'):
                        is_header = False
                    continue
                if '&' in tl:
                    # Table row
                    row = tl.replace('\\\\', '').replace('\\hline', '').strip()
                    cells = [convert_inline(c.strip()) for c in row.split('&')]
                    tag = 'th' if is_header else 'td'
                    out.append('<tr>' + ''.join(f'<{tag}>{c}</{tag}>' for c in cells) + '</tr>')
            out.append('</table>')
            continue
        
        # Description environment → definition list
        if '\\begin{description}' in line:
            out.append('<dl>')
            i += 1
            continue
        if '\\end{description}' in line:
            out.append('</dl>')
            i += 1
            continue
            
        # Skip other environments we can't easily convert
        if re.match(r'\\begin\{(flushright|sloppypar|minipage)', line):
            i += 1
            continue
        if re.match(r'\\end\{(flushright|sloppypar|minipage)', line):
            i += 1
            continue
            
        # Skip lines that are pure LaTeX commands
        if re.match(r'^\\(renewcommand|setlength|addcontentsline|footnote|begin\{|end\{)', line.strip()):
            i += 1
            continue
        
        # Blank lines -> paragraph break
        if not line.strip():
            i += 1
            continue
            
        # Regular text lines -> paragraphs
        if line.strip() and not line.strip().startswith('\\') and not line.strip().startswith('%'):
            para = convert_inline(line.strip())
            i += 1
            # Collect continuation lines
            while i < len(tex_lines):
                next_line = tex_lines[i].strip()
                if not next_line or next_line.startswith('\\section') or next_line.startswith('\\subsection') or next_line.startswith('\\chapter') or next_line.startswith('\\begin{') or next_line.startswith('\\end{') or next_line.startswith('%'):
                    break
                para += ' ' + convert_inline(next_line)
                i += 1
            out.append(f'<p>{para}</p>')
            continue
        
        # Lines starting with LaTeX commands that contain text
        if line.strip().startswith('\\') and not line.strip().startswith('%'):
            text = convert_inline(line.strip())
            if text.strip():
                out.append(f'<p>{text}</p>')
        
        i += 1
    
    return '\n'.join(out)


def convert_inline(text):
    """Convert inline LaTeX to HTML."""
    # Remove comments
    text = re.sub(r'(?<!\\)%.*$', '', text)
    
    # Footnotes -> clickable superscripts with URLs extracted
    def fn_replace(m):
        fn_raw = m.group(1)
        # Extract URL if present
        url_match = re.search(r'\\url\{([^}]+)\}', fn_raw)
        url = url_match.group(1) if url_match else None
        # Clean inner LaTeX for tooltip text
        fn_clean = re.sub(r'\\url\{([^}]+)\}', r'\1', fn_raw)
        fn_clean = re.sub(r'\\texttt\{([^}]+)\}', r'\1', fn_clean)
        fn_clean = re.sub(r'\\[a-zA-Z]+\{([^}]*)\}', r'\1', fn_clean)
        fn_clean = re.sub(r'[{}\\]', '', fn_clean)
        fn_clean = fn_clean.replace('~', ' ').replace('``', '"').replace("''", '"').strip()
        fn_clean_attr = fn_clean[:300].replace('"', '&quot;').replace("'", '&#39;')
        if url:
            return f'<sup class="footnote-ref"><a href="{url}" target="_blank" style="color:var(--bitcoin);text-decoration:none" title="{fn_clean_attr}">†</a></sup>'
        else:
            return f'<sup class="footnote-ref" title="{fn_clean_attr}">†</sup>'
    # Handle nested braces in footnotes (up to 2 levels deep)
    text = re.sub(r'\\footnote\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}', fn_replace, text)
    
    # Text formatting
    text = re.sub(r'\\textbf\{([^}]+)\}', r'<strong>\1</strong>', text)
    text = re.sub(r'\\textit\{([^}]+)\}', r'<em>\1</em>', text)
    text = re.sub(r'\\emph\{([^}]+)\}', r'<em>\1</em>', text)
    text = re.sub(r'\\texttt\{([^}]+)\}', r'<code>\1</code>', text)
    text = re.sub(r'\\textsc\{([^}]+)\}', r'<span style="font-variant:small-caps">\1</span>', text)
    
    # Hex annotation commands
    for cmd in ['hexver','hexvar','hextxid','hexvout','hexscriptsig','hexseq','hexval','hexspk','hexlock','hexwit','hexmark','hexin','hexout']:
        text = re.sub(r'\\' + cmd + r'\{([^}]+)\}', r'<code class="hex-inline">\1</code>', text)
    
    # Math — wrap in KaTeX spans for rendering
    def math_replace(m):
        math = m.group(1)
        # Convert common LaTeX math to readable form for KaTeX
        math = math.replace('\\times', '×')
        math = math.replace('\\ldots', '…')
        math = math.replace('\\cdot', '·')
        math = math.replace('\\leq', '≤').replace('\\geq', '≥')
        math = math.replace('\\neq', '≠').replace('\\approx', '≈')
        math = math.replace('\\infty', '∞')
        math = math.replace('\\in', '∈').replace('\\notin', '∉')
        math = math.replace('\\rightarrow', '→').replace('\\leftarrow', '←')
        math = math.replace('\\Rightarrow', '⇒')
        math = math.replace('\\bmod', 'mod')
        math = math.replace('\\text{x}', 'x')
        math = math.replace('\\allowbreak', '')
        return f'<span class="math" title="{math}">{math}</span>'
    text = re.sub(r'\$([^$]+)\$', math_replace, text)
    text = re.sub(r'\\times', '×', text)
    text = re.sub(r'\\ldots', '…', text)
    text = re.sub(r'\\allowbreak', '', text)
    
    # Special chars
    text = text.replace('\\&', '&amp;')
    text = text.replace('---', '—')
    text = text.replace('--', '–')
    text = text.replace('``', '"')
    text = text.replace("''", '"')
    text = text.replace('`', ''')
    text = text.replace("'", ''')
    text = text.replace('~', ' ')
    text = text.replace('\\\\', '<br>')
    text = text.replace('\\,', ' ')
    text = text.replace('\\;', ' ')
    text = text.replace('\\quad', '  ')
    text = text.replace('\\_', '_')
    text = text.replace('\\%', '%')
    text = text.replace('\\#', '#')
    text = text.replace('\\$', '$')
    
    # Number formatting
    text = re.sub(r'\{,\}', ',', text)
    
    # URLs
    text = re.sub(r'\\url\{([^}]+)\}', r'<a href="\1" target="_blank">\1</a>', text)
    text = re.sub(r'\\href\{([^}]+)\}\{([^}]+)\}', r'<a href="\1" target="_blank">\2</a>', text)
    
    # Clean up remaining LaTeX commands
    text = re.sub(r'\\[a-zA-Z]+\{([^}]*)\}', r'\1', text)  # Generic: \cmd{text} -> text
    text = re.sub(r'\\[a-zA-Z]+', '', text)  # Remove bare commands
    text = re.sub(r'[{}]', '', text)  # Remove stray braces
    
    return text.strip()


def build_page(body_html, ch_num, ch_title, part_name, prev_ch=None, next_ch=None):
    """Wrap body content in the full page template."""
    
    # Build nav links
    nav_items = []
    ch_data = [
        (1,"The Raw Transaction"),(2,"The Script Machine"),(3,"Hashing and Signing"),
        (4,"P2PK"),(5,"P2PKH"),(6,"P2SH"),(7,"Multisig"),
        (8,"SegWit"),(9,"P2WPKH"),(10,"P2WSH"),
        (11,"Taproot"),(12,"Tapscript"),
        (13,"Coinbase"),(14,"OP_RETURN"),(15,"Timelocks"),(16,"RBF & CPFP"),
        (17,"Lightning"),(18,"Ordinals"),(19,"Runes"),
    ]
    for num, short in ch_data:
        active = ' class="active"' if num == ch_num else ''
        nav_items.append(f'<a href="ch{num:02d}.html" title="{short}"{active}>{num}</a>')
    nav_html = ''.join(nav_items)
    
    # Prev/next
    if ch_num == 0:  # front matter
        prev_html = '<a href="index.html">← Home</a>'
        next_html = '<a href="ch01.html">Ch. 1 →</a>'
    elif ch_num > 19:  # appendices
        prev_html = f'<a href="app{chr(64+ch_num-19)}.html">← Previous</a>' if ch_num > 20 else '<a href="ch19.html">← Ch. 19</a>'
        next_html = f'<a href="app{chr(64+ch_num-18)}.html">Next →</a>' if ch_num < 23 else '<span></span>'
    else:
        prev_html = f'<a href="ch{ch_num-1:02d}.html">← Ch. {ch_num-1}</a>' if ch_num > 1 else '<a href="frontmatter.html">← Preface</a>'
        next_html = f'<a href="ch{ch_num+1:02d}.html">Ch. {ch_num+1} →</a>' if ch_num < 19 else '<a href="appA.html">Appendix A →</a>'
    
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Ch. {ch_num}: {ch_title} — Every Byte Tells a Story</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-header">
  <div class="logo"><a href="index.html" style="color:white;text-decoration:none">Every Byte Tells a Story</a><span class="accent"> ₿</span></div>
  <nav>{nav_html}</nav>
</header>
<div class="content-wrap">
  <span class="chapter-label">{part_name}</span>
  {body_html}
  <div class="chapter-nav">
    {prev_html}
    {next_html}
  </div>
</div>
<footer style="text-align:center;padding:2rem;color:var(--warm-gray);font-size:0.8rem;">
  <em>Every Byte Tells a Story</em> · Imagined by Brian Hirschfield · Magic Internet Math Academy · 2026
</footer>
</body>
</html>'''


if __name__ == '__main__':
    import os
    tex_file = sys.argv[1]
    start = int(sys.argv[2])
    end = int(sys.argv[3])
    output_file = sys.argv[4]
    ch_num = int(sys.argv[5])
    ch_title = sys.argv[6]
    part_name = sys.argv[7]
    
    with open(tex_file, 'r') as f:
        all_lines = f.readlines()
    
    chunk = all_lines[start-1:end-1]
    body = tex2html(chunk, chapter_num=ch_num)
    page = build_page(body, ch_num, ch_title, part_name)
    
    with open(output_file, 'w') as f:
        f.write(page)
    
    print(f"Wrote {output_file} ({len(page)} bytes)")

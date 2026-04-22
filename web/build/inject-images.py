#!/usr/bin/env python3
"""Replace [Diagram] placeholders with web-native HTML diagrams or styled placeholders."""
import os, glob, importlib.util

WEB_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load diagram functions
spec = importlib.util.spec_from_file_location("diagrams", os.path.join(os.path.dirname(__file__), "diagrams.py"))
diagrams = importlib.util.module_from_spec(spec)
spec.loader.exec_module(diagrams)

DIAGRAM_MAP = diagrams.DIAGRAM_FUNCTIONS

def inject():
    placeholder = '<p><em>[Diagram — see PDF edition]</em></p>'
    styled = '<p style="text-align:center;color:#807669;font-style:italic;padding:0.8rem;background:#fafaf5;border-radius:4px;border:1px dashed #e0ddd6;font-size:0.85rem">📐 Diagram — interactive version coming soon</p>'
    
    for html_file in sorted(glob.glob(os.path.join(WEB_DIR, "ch*.html"))):
        basename = os.path.basename(html_file)
        
        with open(html_file, 'r') as f:
            content = f.read()
        
        count = content.count(placeholder)
        if count == 0:
            continue
        
        parts = content.split(placeholder)
        new_content = []
        replaced = 0
        
        for i, part in enumerate(parts):
            new_content.append(part)
            if i < len(parts) - 1:
                occurrence = i + 1
                key = (basename, occurrence)
                
                if key in DIAGRAM_MAP and DIAGRAM_MAP[key] is not None:
                    new_content.append(DIAGRAM_MAP[key]())
                    replaced += 1
                else:
                    new_content.append(styled)
        
        result = ''.join(new_content)
        
        with open(html_file, 'w') as f:
            f.write(result)
        
        print(f"{basename}: {count} total, {replaced} HTML diagrams, {count-replaced} placeholders")

if __name__ == '__main__':
    inject()

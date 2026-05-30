# -*- coding: utf-8 -*-
import os
import re

full_thesis_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\المذكرة الكاملة - الإلحاد المعاصر.md"
output_path = r"d:\06. Antigravity\extracted_footnotes.txt"

if not os.path.exists(full_thesis_path):
    print("File not found")
else:
    try:
        with open(full_thesis_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Find all footnotes in the form [^number]: content
        footnotes = re.findall(r'^\[\^(\d+)\]:\s*(.*)', content, re.MULTILINE)
        
        with open(output_path, "w", encoding="utf-8") as out:
            out.write(f"Total footnotes found: {len(footnotes)}\n\n")
            for fn_num, fn_text in footnotes:
                out.write(f"[{fn_num}]: {fn_text}\n")
        print(f"Extracted {len(footnotes)} footnotes successfully.")
    except Exception as e:
        print(f"Error: {e}")

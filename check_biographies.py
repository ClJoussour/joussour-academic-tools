# -*- coding: utf-8 -*-
import os
import re

full_thesis_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\المذكرة الكاملة - الإلحاد المعاصر.md"
output_path = r"d:\06. Antigravity\biography_check_report.txt"

if not os.path.exists(full_thesis_path):
    print("File not found")
else:
    try:
        with open(full_thesis_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Find all footnotes
        footnotes = re.findall(r'^\[\^(\d+)\]:\s*(.*)', content, re.MULTILINE)
        
        biographies = []
        for fn_num, fn_text in footnotes:
            # Check if footnote contains biographical indicators
            # e.g., words like "ولد في", "توفي سنة", "فيلسوف", "هو", "كان" followed by historical dates
            # and is longer than a simple citation
            if any(k in fn_text for k in ["ولد ", "توفي ", "فيلسوف", "عالم ", "مؤرخ ", "القرن ", "هـ", "م"]) and len(fn_text) > 80:
                # Exclude purely publication metadata like "بيروت: دار الفكر، 1414هـ"
                # If it has more descriptive text about a person
                if re.search(r'(ولد|توفي|فيلسوف|عالم|فقيه|متكلم|صاحب|أحد|من أبرز|عُرف بـ)', fn_text):
                    biographies.append((fn_num, fn_text))
                    
        with open(output_path, "w", encoding="utf-8") as out:
            out.write(f"Total potential biographical footnotes: {len(biographies)}\n\n")
            for fn_num, fn_text in biographies:
                out.write(f"Footnote [{fn_num}]: {fn_text}\n\n")
        print(f"Identified {len(biographies)} potential biography footnotes.")
    except Exception as e:
        print(f"Error: {e}")

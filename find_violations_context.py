# -*- coding: utf-8 -*-
import os
import re

full_thesis_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\المذكرة الكاملة - الإلحاد المعاصر.md"
output_path = r"d:\06. Antigravity\violations_context.txt"

if not os.path.exists(full_thesis_path):
    print("File not found")
else:
    try:
        with open(full_thesis_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        with open(output_path, "w", encoding="utf-8") as out:
            out.write("Matches for 'أرى':\n")
            for idx, line in enumerate(lines):
                if re.search(r'\bأرى\b', line):
                    out.write(f"Line {idx+1}: {line.strip()}\n")
                    
            out.write("\nMatches for 'الدكتور':\n")
            for idx, line in enumerate(lines):
                if re.search(r'\bالدكتور\b', line):
                    out.write(f"Line {idx+1}: {line.strip()}\n")
                    
            out.write("\nMatches for 'الشيخ':\n")
            for idx, line in enumerate(lines):
                if re.search(r'\bالشيخ\b', line):
                    out.write(f"Line {idx+1}: {line.strip()}\n")
        print("Written context of violations to violations_context.txt")
    except Exception as e:
        print(f"Error: {e}")

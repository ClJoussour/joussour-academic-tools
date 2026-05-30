# -*- coding: utf-8 -*-
import os

full_thesis_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\المذكرة الكاملة - الإلحاد المعاصر.md"
output_path = r"d:\06. Antigravity\ghazali_search_results.txt"

if not os.path.exists(full_thesis_path):
    print("File not found")
else:
    try:
        with open(full_thesis_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        matches = [line for line in content.split('\n') if "ثلاثية" in line or "الغزالي" in line]
        
        with open(output_path, "w", encoding="utf-8") as out:
            out.write(f"Found {len(matches)} matching lines:\n\n")
            for idx, m in enumerate(matches):
                out.write(f"Line {idx+1}: {m}\n\n")
        print("Written search results successfully to ghazali_search_results.txt")
    except Exception as e:
        print(f"Error: {e}")

# -*- coding: utf-8 -*-
import os

methodology_dir = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\05. المنهجية"
output_path = r"d:\06. Antigravity\triad_search_results.txt"

matches = []
for root, dirs, files in os.walk(methodology_dir):
    for file in files:
        if file.endswith(".md"):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    for line_num, line in enumerate(f):
                        if "ثلاثية" in line:
                            matches.append((file, line_num+1, line.strip()))
            except Exception as e:
                pass
                
with open(output_path, "w", encoding="utf-8") as out:
    if matches:
        out.write(f"Found {len(matches)} matches:\n\n")
        for file, line, text in matches:
            out.write(f"{file} (line {line}): {text}\n\n")
    else:
        out.write("No matches found for 'ثلاثية' in methodology folder.")

print("Written successfully to triad_search_results.txt")

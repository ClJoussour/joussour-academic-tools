# -*- coding: utf-8 -*-
import os

vault_dir = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)"
chapters_dir = os.path.join(vault_dir, "03. فصول المذكرة")

output_file = r"d:\06. Antigravity\thesis_headings_map.txt"

with open(output_file, "w", encoding="utf-8") as out:
    out.write("============================================================\n")
    out.write("THESIS STRUCTURE MAP (A TO Z)\n")
    out.write("============================================================\n\n")
    
    for root, dirs, files in os.walk(chapters_dir):
        for file in files:
            if file.endswith(".md"):
                filepath = os.path.join(root, file)
                rel_path = os.path.relpath(filepath, vault_dir)
                out.write(f"### FILE: {rel_path}\n")
                out.write(f"Size: {os.path.getsize(filepath)} bytes\n")
                
                try:
                    with open(filepath, "r", encoding="utf-8") as f:
                        lines = f.readlines()
                        out.write(f"Lines: {len(lines)}\n")
                        
                        # Count footnotes and wikilinks
                        footnotes = 0
                        footnote_defs = 0
                        wikilinks = 0
                        word_count = 0
                        
                        for line in lines:
                            word_count += len(line.split())
                            if "[^" in line:
                                # count occurrences of [^...]
                                footnotes += line.count("[^")
                            if line.startswith("[^"):
                                footnote_defs += 1
                            if "[[" in line:
                                wikilinks += line.count("[[")
                        
                        out.write(f"Words: {word_count}\n")
                        out.write(f"Footnote references in text: {footnotes} (Definitions in footnotes: {footnote_defs})\n")
                        out.write(f"Wikilinks: {wikilinks}\n")
                        out.write("Headings:\n")
                        
                        for line in lines:
                            if line.startswith("#"):
                                out.write(f"  {line.strip()}\n")
                except Exception as e:
                    out.write(f"  Error reading: {e}\n")
                out.write("\n" + "-"*60 + "\n\n")

print(f"Map successfully written to {output_file}")

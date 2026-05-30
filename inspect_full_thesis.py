# -*- coding: utf-8 -*-
import os

full_thesis_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\المذكرة الكاملة - الإلحاد المعاصر.md"
output_path = r"d:\06. Antigravity\full_thesis_headings.txt"

if not os.path.exists(full_thesis_path):
    with open(output_path, "w", encoding="utf-8") as out:
        out.write("Full thesis file does not exist!")
else:
    try:
        with open(full_thesis_path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        with open(output_path, "w", encoding="utf-8") as out:
            out.write(f"Full thesis file exists. Size: {os.path.getsize(full_thesis_path)} bytes\n")
            out.write(f"Lines: {len(lines)}\n\n")
            out.write("Headings found in compiled file:\n")
            for idx, line in enumerate(lines):
                if line.startswith("#"):
                    out.write(f"Line {idx+1}: {line.strip()}\n")
            print("Written successfully to full_thesis_headings.txt")
    except Exception as e:
        print(f"Error: {e}")

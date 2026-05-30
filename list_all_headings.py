# -*- coding: utf-8 -*-
import os

vault_dir = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)"
chapters_dir = os.path.join(vault_dir, "03. فصول المذكرة")

print("Files in 03. فصول المذكرة:")
for root, dirs, files in os.walk(chapters_dir):
    for file in files:
        if file.endswith(".md"):
            rel_path = os.path.relpath(os.path.join(root, file), vault_dir)
            print(f"- {rel_path}")
            # Print headings
            filepath = os.path.join(root, file)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    for line in f:
                        if line.startswith("#"):
                            print(f"  {line.strip()}")
            except Exception as e:
                print(f"  Error reading: {e}")

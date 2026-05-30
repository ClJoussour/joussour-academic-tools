# -*- coding: utf-8 -*-
import os

paths = [
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الأول - الجذور التاريخية والتيارات الفلسفية الكبرى.md",
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثاني - الفلاسفة المعاصرون وأبرز أدلتهم.md",
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثالث - النقد والتفنيد.md"
]

with open("inspection_report.txt", "w", encoding="utf-8") as out:
    for p in paths:
        out.write("="*80 + "\n")
        out.write(f"FILE: {os.path.basename(p)}\n")
        out.write(f"PATH: {p}\n")
        if not os.path.exists(p):
            out.write("DOES NOT EXIST!\n")
            continue
        size = os.path.getsize(p)
        lines = open(p, encoding="utf-8").readlines()
        out.write(f"SIZE: {size} bytes\n")
        out.write(f"LINES: {len(lines)}\n")
        out.write("--- FIRST 50 LINES ---\n")
        for idx, line in enumerate(lines[:50]):
            out.write(f"{idx+1:02d}: {line}")
        out.write("\n" + "="*80 + "\n\n")

print("Inspection report written successfully to inspection_report.txt")

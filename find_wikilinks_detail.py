# -*- coding: utf-8 -*-
import re
import os

files = [
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الأول - الجذور التاريخية والتيارات الفلسفية الكبرى.md",
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثاني - الفلاسفة المعاصرون وأبرز أدلتهم.md",
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثالث - النقد والتفنيد.md"
]

for fp in files:
    print(f"=== {os.path.basename(fp)} ===")
    lines = open(fp, encoding="utf-8").readlines()
    for idx, line in enumerate(lines):
        matches = re.findall(r'\[\[([^\]]+)\]\]', line)
        if matches:
            # check if it's in the related cards section
            is_related = idx > len(lines) - 30 and ("بطاقات ذات صلة" in "".join(lines[idx-10:idx+2]) or "🕸️" in line)
            print(f"Line {idx+1:03d} (Related Section: {is_related}): {line.strip()}")
    print()

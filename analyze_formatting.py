# -*- coding: utf-8 -*-
import re
import os

files = [
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الأول - الجذور التاريخية والتيارات الفلسفية الكبرى.md",
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثاني - الفلاسفة المعاصرون وأبرز أدلتهم.md",
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثالث - النقد والتفنيد.md"
]

for fp in files:
    print(f"Checking {os.path.basename(fp)}:")
    content = open(fp, encoding="utf-8").read()
    
    # 1. Check wikilinks
    wikilinks = re.findall(r'\[\[([^\]]+)\]\]', content)
    print(f"  Wikilinks found: {len(wikilinks)}")
    for wl in wikilinks:
        print(f"    - {wl}")
        
    # 2. Check footnotes
    refs = re.findall(r'\[\^(\d+)\]', content)
    defs = re.findall(r'^\[\^(\d+)\]:', content, re.MULTILINE)
    
    # Filter out duplicate references in prose
    unique_refs = sorted(list(set(refs)), key=int)
    unique_defs = sorted(list(set(defs)), key=int)
    
    print(f"  Footnote references in text: {len(refs)} (unique: {len(unique_refs)}) - {unique_refs}")
    print(f"  Footnote definitions: {len(defs)} (unique: {len(unique_defs)}) - {unique_defs}")
    
    orphans = set(refs) - set(defs)
    if orphans:
        print(f"  ORPHANED REFERENCES (no definition): {orphans}")
    unused_defs = set(defs) - set(refs)
    if unused_defs:
        print(f"  UNUSED DEFINITIONS (no reference): {unused_defs}")
        
    print("-" * 50)

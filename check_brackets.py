# -*- coding: utf-8 -*-
import os

files = [
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الأول - الجذور التاريخية والتيارات الفلسفية الكبرى.md",
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثاني - الفلاسفة المعاصرون وأبرز أدلتهم.md",
    r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثالث - النقد والتفنيد.md"
]

def check_brackets(filepath):
    content = open(filepath, encoding="utf-8").read()
    
    # We ignore brackets inside code blocks or formulas
    # For a simple check, we count occurrences:
    counts = {
        '(': content.count('('),
        ')': content.count(')'),
        '[': content.count('['),
        ']': content.count(']'),
        '{': content.count('{'),
        '}': content.count('}')
    }
    
    print(f"Brackets count for {os.path.basename(filepath)}:")
    print(f"  (): {counts['(']} / {counts[')']} (diff: {counts['('] - counts[')']})")
    print(f"  []: {counts['[']} / {counts[']']} (diff: {counts['['] - counts[']']})")
    print(f"  {{}}: {counts['{']} / {counts['}']} (diff: {counts['{'] - counts['}']})")
    
    # Check if there are any unmatched pairs line-by-line
    lines = content.split('\n')
    for idx, line in enumerate(lines):
        # simple check for brackets on single line
        p_diff = line.count('(') - line.count(')')
        b_diff = line.count('[') - line.count(']')
        if p_diff != 0:
            # check if it contains a formula which might have parentheses, or if it is a real issue
            if '$$' not in line:
                print(f"    Line {idx+1:03d} has unmatched (): {line.strip()}")
        if b_diff != 0:
            if '$$' not in line and not line.strip().startswith('[^'):
                print(f"    Line {idx+1:03d} has unmatched []: {line.strip()}")

for fp in files:
    check_brackets(fp)
    print("-" * 50)

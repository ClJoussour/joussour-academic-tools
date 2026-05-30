# -*- coding: utf-8 -*-
import sys

sys.stdout.reconfigure(encoding='utf-8')

file1_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الأول - الجذور التاريخية والتيارات الفلسفية الكبرى.md"
file3_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثالث - النقد والتفنيد.md"

# Debug File 1
content1 = open(file1_path, encoding='utf-8').read().replace('\r\n', '\n')
print("File 1 length:", len(content1))

# Let's search for "المطلب الرابع: الفلاسفة الكلاسيكيون وروافد الفكر الإلحادي"
idx1 = content1.find("## المطلب الرابع: الفلاسفة الكلاسيكيون وروافد الفكر الإلحادي")
if idx1 != -1:
    print("Found Matalib 4 in File 1 at index:", idx1)
    # Print the next 600 characters
    print("=== File 1 snippet ===")
    print(content1[idx1:idx1+600])
else:
    print("Matalib 4 not found in File 1!")

# Debug File 3
content3 = open(file3_path, encoding='utf-8').read().replace('\r\n', '\n')
print("\nFile 3 length:", len(content3))

# Let's search for "أما بخصوص مشكلة الشر القرائنية"
idx3 = content3.find("أما بخصوص مشكلة الشر القرائنية")
if idx3 != -1:
    print("Found Rowe section in File 3 at index:", idx3)
    print("=== File 3 snippet ===")
    print(content3[idx3:idx3+600])
else:
    print("Rowe section not found in File 3!")

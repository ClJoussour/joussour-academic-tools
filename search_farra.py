# -*- coding: utf-8 -*-
import sqlite3
import sys

sys.stdout.reconfigure(encoding='utf-8')

master_path = r"D:\shamela4\database\master.db"
conn = sqlite3.connect(master_path)
cursor = conn.cursor()

# Search for الفراء or معاني القرآن
cursor.execute("""
    SELECT b.book_id, b.book_name, b.major_ondisk, a.author_name, c.category_name
    FROM book b
    LEFT JOIN author a ON b.main_author = a.author_id
    LEFT JOIN category c ON b.book_category = c.category_id
    WHERE b.book_name LIKE '%معاني القرآن%' AND a.author_name LIKE '%الفراء%'
""")

rows = cursor.fetchall()
for r in rows:
    print(r)

conn.close()

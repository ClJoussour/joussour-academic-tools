# -*- coding: utf-8 -*-
import sqlite3
import sys

sys.stdout.reconfigure(encoding='utf-8')

db_path = r"D:\shamela4\database\book\634\23634.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("SELECT * FROM page LIMIT 5")
rows = cursor.fetchall()
print("First 5 rows of page:")
for r in rows:
    print(r)

cursor.execute("SELECT * FROM title LIMIT 5")
rows_title = cursor.fetchall()
print("\nFirst 5 rows of title:")
for r in rows_title:
    print(r)

conn.close()

# -*- coding: utf-8 -*-
import sqlite3
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

db_path = r"D:\shamela4\database\book\411\145411.db"

if not os.path.exists(db_path):
    print("Book DB not found")
    sys.exit(1)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Get tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [t[0] for t in cursor.fetchall()]
print("Tables:", tables)

# Get columns of 'page' table if it exists
if "page" in tables:
    cursor.execute("PRAGMA table_info(page)")
    cols = cursor.fetchall()
    print("Page table columns:")
    for c in cols:
        print(f"  {c[1]} ({c[2]})")
        
# Get a sample row from page
try:
    cursor.execute("SELECT * FROM page LIMIT 1")
    row = cursor.fetchone()
    print("Sample row:", row)
except Exception as e:
    print("Error getting sample row:", e)

conn.close()

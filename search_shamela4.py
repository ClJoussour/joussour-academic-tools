# -*- coding: utf-8 -*-
import sqlite3
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

master_path = r"D:\shamela4\database\master.db"
book_dir = r"D:\shamela4\database\book"

books = [
    u"معاني القرآن",
    u"المحتسب",
    u"التمهيد",
    u"الفصل في الملل",
    u"المنقذ من الضلال",
    u"الحيوان",
    u"مفتاح دار السعادة",
    u"النبوات",
    u"تلبيس إبليس",
    u"درء تعارض العقل",
    u"شرح العقائد",
    u"تهافت الفلاسفة"
]

if not os.path.exists(master_path):
    print("Master DB not found")
    sys.exit(1)

conn = sqlite3.connect(master_path)
cursor = conn.cursor()

print("Checking books in Shamela 4:")
for b in books:
    print(f"\n=== Search: {b} ===")
    cursor.execute("""
        SELECT b.book_id, b.book_name, b.major_ondisk, a.author_name, c.category_name
        FROM book b
        LEFT JOIN author a ON b.main_author = a.author_id
        LEFT JOIN category c ON b.book_category = c.category_id
        WHERE b.book_name LIKE ? AND b.hidden = 0
        LIMIT 5
    """, (f"%{b}%",))
    
    rows = cursor.fetchall()
    if not rows:
        print("  No matches found")
    for r in rows:
        bkid, bkname, ondisk, auth, cat = r
        status = "✅ Downloaded" if ondisk > 0 else "❌ Not Downloaded"
        print(f"  Book ID: {bkid} | Name: {bkname} | Author: {auth} | Category: {cat} | Status: {status}")
        
        if ondisk > 0:
            folder = str(bkid // 1000).zfill(3)
            bk_path = os.path.join(book_dir, folder, f"{bkid}.db")
            print(f"    Path: {bk_path} (Exists: {os.path.exists(bk_path)})")

conn.close()

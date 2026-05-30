# -*- coding: utf-8 -*-
import sqlite3
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

book_dir = r"D:\shamela4\database\book"

def get_page_by_num(book_id, part_num, page_num):
    folder = str(book_id % 1000).zfill(3)
    db_path = os.path.join(book_dir, folder, f"{book_id}.db")
    if not os.path.exists(db_path):
        return f"Book DB not found: {db_path}"
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Check table columns first
        cursor.execute("PRAGMA table_info(page)")
        cols = [c[1] for c in cursor.fetchall()]
        
        # Build query
        query = "SELECT id, page, part, nass, foot FROM page WHERE 1=1"
        params = []
        if "part" in cols:
            query += " AND part = ?"
            params.append(part_num)
        if "page" in cols:
            query += " AND page = ?"
            params.append(page_num)
            
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        
        if not rows:
            return f"Page {page_num} part {part_num} not found in book {book_id}"
        
        res = []
        for r in rows:
            pid, pnum, pt, nass, foot = r
            res.append(f"--- Book: {book_id} | Vol: {pt} | Page: {pnum} | ID: {pid} ---\n{nass}\n\nFootnote:\n{foot}\n")
        return "\n".join(res)
    except Exception as e:
        return f"Error: {e}"

def search_book_text(book_id, query_str, limit=5):
    folder = str(book_id % 1000).zfill(3)
    db_path = os.path.join(book_dir, folder, f"{book_id}.db")
    if not os.path.exists(db_path):
        return f"Book DB not found: {db_path}"
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT id, page, part, nass FROM page
            WHERE nass LIKE ? LIMIT ?
        """, (f"%{query_str}%", limit))
        
        rows = cursor.fetchall()
        conn.close()
        
        if not rows:
            return f"No results for '{query_str}' in book {book_id}"
        
        res = []
        for r in rows:
            pid, pnum, pt, nass = r
            snippet = nass[:300] + "..." if len(nass) > 300 else nass
            res.append(f"Book: {book_id} | Vol: {pt} | Page: {pnum} | ID: {pid}\nSnippet:\n{snippet}\n")
        return "\n".join(res)
    except Exception as e:
        return f"Error: {e}"

print("=== 1. Al-Farra (23634) Vol 1 Page 402 ===")
print(get_page_by_num(23634, 1, 402))

print("\n=== 2. Ibn Jinni (8660) Vol 1 Page 261-262 ===")
print(get_page_by_num(8660, 1, 261))
print(get_page_by_num(8660, 1, 262))

print("\n=== 3. Al-Baqillani (6389) Search for الدهرية ===")
print(search_book_text(6389, "الدهرية", 3))

print("\n=== 4. Ibn Hazm (6521) Search for قدم العالم ===")
print(search_book_text(6521, "قدم العالم", 3))

print("\n=== 5. Al-Ghazali (9246) Search for الدهريون ===")
print(search_book_text(9246, "الدهريون", 3))

# -*- coding: utf-8 -*-
import subprocess
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

gold_script = r"D:\06. Antigravity\golden-shamela-mcp\src\query.ps1"
output_file = r"D:\06. Antigravity\extracted_quotes.txt"

queries = [
    # (Label, BookId, Vol, Page)
    ("Al-Farra Ma'ani al-Qur'an", 3067, 1, 402),
    ("Ibn Jinni Al-Muhtasib Page 261", 6147, 1, 261),
    ("Ibn Jinni Al-Muhtasib Page 262", 6147, 1, 262),
    ("Al-Baqillani Al-Temhid Page 35", 5214, 1, 35),
    ("Al-Baqillani Al-Temhid Page 36", 5214, 1, 36),
    ("Ibn Hazm Al-Fisal Vol 1 Page 24", 5267, 1, 24),
    ("Ibn Hazm Al-Fisal Vol 1 Page 25", 5267, 1, 25),
    ("Al-Ghazali Al-Munqidh Page 114", 6340, 1, 114),
    ("Al-Jahiz Al-Hayawan Vol 1 Page 120", 3119, 1, 120),
    ("Ibn al-Qayyim Miftah Dar al-Sa'adah Vol 1 Page 320", 5394, 1, 320),
    ("Ibn Taymiyyah Al-Nubuwwat Vol 1 Page 340", 1065, 1, 340),
    ("Ibn al-Jawzi Talbis Iblis Page 102", 918, 1, 102),
    ("Ibn Taymiyyah Dar' Ta'arud Vol 1 Page 185", 2614, 1, 185),
    ("Al-Taftazani Sharh al-Aqa'id Page 12", 102958, 1, 12),
    ("Al-Taftazani Sharh al-Aqa'id Page 13", 102958, 1, 13),
    ("Al-Ghazali Tahafut al-Falasifah Page 239", 625, 1, 239),
    ("Al-Ghazali Tahafut al-Falasifah Page 240", 625, 1, 240),
    ("Al-Ghazali Tahafut al-Falasifah Page 135", 625, 1, 135)
]

def fetch_page(book_id, vol, page_num):
    args = [
        "powershell.exe",
        "-ExecutionPolicy", "Bypass",
        "-File", gold_script,
        "-Action", "GetPageByNumber",
        "-BookId", str(book_id),
        "-PageNumber", str(page_num),
        "-Volume", str(vol)
    ]
    try:
        res = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
        if res.returncode == 0:
            output = res.stdout.strip()
            if output:
                data = json.loads(output)
                if isinstance(data, list) and len(data) > 0:
                    return data[0].get("content", "")
                elif isinstance(data, dict):
                    if "error" in data:
                        return f"Error: {data['error']}"
                    return data.get("content", "")
            return "No output"
        else:
            return f"Process Error: {res.stderr}"
    except Exception as e:
        return f"Exception: {e}"

with open(output_file, "w", encoding="utf-8") as out:
    for label, bkid, vol, pg in queries:
        print(f"Fetching {label} (Book {bkid}, Vol {vol}, Page {pg})...")
        content = fetch_page(bkid, vol, pg)
        out.write(f"==================================================\n")
        out.write(f"LABEL: {label} | Book ID: {bkid} | Vol: {vol} | Page: {pg}\n")
        out.write(f"==================================================\n")
        out.write(content)
        out.write("\n\n")

print("Done! Extracted quotes are in extracted_quotes.txt")

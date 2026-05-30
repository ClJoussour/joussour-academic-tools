# -*- coding: utf-8 -*-
import subprocess
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Run queries in 5394 and 97057 to see page ranges
gold_script = r"D:\06. Antigravity\golden-shamela-mcp\src\query.ps1"

def check_range(book_id):
    args = [
        "powershell.exe",
        "-ExecutionPolicy", "Bypass",
        "-File", gold_script,
        "-Action", "GetTOC",
        "-BookId", str(book_id),
        "-Limit", "10"
    ]
    res = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
    print(f"=== Book {book_id} TOC ===")
    print(res.stdout)

check_range(5394)
check_range(97057)

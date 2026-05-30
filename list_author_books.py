# -*- coding: utf-8 -*-
import subprocess
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

authors = [
    "الجويني",
    "الباقلاني",
    "الغزالي",
    "الرازي",
    "الآمدي",
    "الشهرستاني",
    "الإيجي",
    "التفتازاني",
    "الجرجاني",
    "صبري",
    "البوطي",
    "الأشعري"
]

for auth in authors:
    print(f"=== Author: {auth} ===")
    try:
        # We can search by author name in the query.ps1 SearchBooks action
        # Let's see if query.ps1 SearchBooks searches by author name as well:
        # In query.ps1: "AND (b.bk LIKE '%$escapedQuery%' OR b.auth LIKE '%$escapedQuery%')"
        # Yes! It searches both.
        args = [
            "powershell.exe",
            "-ExecutionPolicy", "Bypass",
            "-File", "D:\\06. Antigravity\\golden-shamela-mcp\\src\\query.ps1",
            "-Action", "SearchBooks",
            "-Query", auth,
            "-Limit", "15"
        ]
        result = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
        if result.returncode == 0:
            output = result.stdout.strip()
            if output:
                try:
                    data = json.loads(output)
                    if isinstance(data, list):
                        for item in data:
                            print(f"  Book ID: {item.get('book_id')} | Name: {item.get('book_name')} | Author: {item.get('author_name')} | Category: {item.get('category_name')}")
                    else:
                        item = data
                        print(f"  Book ID: {item.get('book_id')} | Name: {item.get('book_name')} | Author: {item.get('author_name')} | Category: {item.get('category_name')}")
                except Exception as je:
                    print(f"  JSON Parse Error: {je}, Raw: {output}")
            else:
                print("  No output")
        else:
            print(f"  Error running command: {result.stderr}")
    except Exception as e:
        print(f"  Failed: {e}")
    print()

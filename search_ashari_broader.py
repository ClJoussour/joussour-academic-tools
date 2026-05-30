# -*- coding: utf-8 -*-
import subprocess
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

queries = [
    "التمهيد",
    "الإرشاد",
    "الجويني",
    "الباقلاني",
    "مصطفى صبري",
    "البوطي",
    "المواقف",
    "نهاية الإقدام",
    "فورك",
    "موقف العقل",
    "اليقينيات",
    "الأوهام المادية"
]

for q in queries:
    print(f"=== Search: {q} ===")
    try:
        args = [
            "powershell.exe",
            "-ExecutionPolicy", "Bypass",
            "-File", "D:\\06. Antigravity\\golden-shamela-mcp\\src\\query.ps1",
            "-Action", "SearchBooks",
            "-Query", q,
            "-Limit", "10"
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
                        # Sometimes it returns a single dict instead of a list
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

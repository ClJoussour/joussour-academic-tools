# -*- coding: utf-8 -*-
import subprocess
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

books = [
    "الاقتصاد في الاعتقاد",
    "التمهيد في الرد على الملحدة",
    "الإرشاد إلى قواطع الأدلة",
    "الشامل في أصول الدين",
    "نهاية الإقدام في علم الكلام",
    "الملل والنحل",
    "المطالب العالية من العلم الإلهي",
    "أبكار الأفكار في أصول الدين",
    "المواقف في علم الكلام",
    "شرح المقاصد",
    "موقف العقل والعلم والعالم",
    "كبرى اليقينيات الكونية",
    "نقض الأوهام المادية",
    "اللمع في الرد",
    "رسالة إلى أهل الثغر",
    "مجرد مقالات الأشعري"
]

for b in books:
    print(f"=== Search: {b} ===")
    try:
        args = [
            "powershell.exe",
            "-ExecutionPolicy", "Bypass",
            "-File", "D:\\06. Antigravity\\golden-shamela-mcp\\src\\query.ps1",
            "-Action", "SearchBooks",
            "-Query", b,
            "-Limit", "5"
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
                        print("  Response is not a list:", data)
                except Exception as je:
                    print(f"  JSON Parse Error: {je}, Raw: {output}")
            else:
                print("  No output")
        else:
            print(f"  Error running command: {result.stderr}")
    except Exception as e:
        print(f"  Failed: {e}")
    print()

# -*- coding: utf-8 -*-
import subprocess
import json
import sys

# Force output to utf-8
sys.stdout.reconfigure(encoding='utf-8')

books = [
    u"معاني القرآن",
    u"المحتسب",
    u"التمهيد للباقلاني",
    u"التمهيد في الرد",
    u"الفصل في الملل",
    u"المنقذ من الضلال",
    u"الحيوان للجاحظ",
    u"الحيوان",
    u"مفتاح دار السعادة",
    u"النبوات",
    u"تلبيس إبليس",
    u"درء تعارض العقل",
    u"العقائد النسفية",
    u"شرح العقائد",
    u"تهافت الفلاسفة"
]

for b in books:
    print(f"=== Search: {b} ===")
    try:
        # Run powershell.exe with bypass execution policy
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
                            print(f"  Book ID: {item.get('book_id')} | Name: {item.get('book_name')} | Category: {item.get('category_name')}")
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

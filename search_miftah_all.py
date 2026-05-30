# -*- coding: utf-8 -*-
import subprocess
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Search book 97057 for some key phrases
phrases = [
    "دلائل الصنع",
    "دلالة الصنع",
    "التشريح",
    "أعضاء الإنسان",
    "التصميم",
    "الحكمة في خلق"
]

gold_script = r"D:\06. Antigravity\golden-shamela-mcp\src\query.ps1"

for p in phrases:
    print(f"=== Search in 97057: '{p}' ===")
    args = [
        "powershell.exe",
        "-ExecutionPolicy", "Bypass",
        "-File", gold_script,
        "-Action", "SearchPages",
        "-BookId", "97057",
        "-Query", p,
        "-Limit", "3"
    ]
    res = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
    if res.returncode == 0 and res.stdout.strip():
        try:
            data = json.loads(res.stdout.strip())
            if isinstance(data, list):
                for item in data:
                    print(f"  Vol: {item.get('volume')} | Page: {item.get('page_number')} | Snippet: {item.get('content')[:150].strip()}...")
            else:
                print("  Response:", data)
        except Exception as e:
            print("  Parse error:", e, "Raw:", res.stdout)
    else:
        print("  No matches or error")
    print()

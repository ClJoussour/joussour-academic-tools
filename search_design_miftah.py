# -*- coding: utf-8 -*-
import subprocess
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

gold_script = r"D:\06. Antigravity\golden-shamela-mcp\src\query.ps1"

keywords = ["خلق الجنين", "منفعة الأعضاء", "صانع الساعات", "بنية الإنسان", "تفكر في خلق", "لو تأملت خلق"]

for kw in keywords:
    print(f"=== Search in 97057: '{kw}' ===")
    args = [
        "powershell.exe",
        "-ExecutionPolicy", "Bypass",
        "-File", gold_script,
        "-Action", "SearchPages",
        "-BookId", "97057",
        "-Query", kw,
        "-Limit", "3"
    ]
    res = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
    if res.returncode == 0 and res.stdout.strip():
        try:
            data = json.loads(res.stdout.strip())
            if isinstance(data, list):
                for item in data:
                    print(f"  Vol: {item.get('volume')} | Page: {item.get('page_number')} | Snippet: {item.get('content')[:200].strip()}...")
            else:
                print("  Response:", data)
        except Exception as e:
            print("  Parse error:", e, "Raw:", res.stdout)
    else:
        print("  No matches or error")
    print()

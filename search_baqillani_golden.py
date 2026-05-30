# -*- coding: utf-8 -*-
import subprocess
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Search for باقلاني or تمهيد
args = [
    "powershell.exe",
    "-ExecutionPolicy", "Bypass",
    "-File", "D:\\06. Antigravity\\golden-shamela-mcp\\src\\query.ps1",
    "-Action", "SearchBooks",
    "-Query", "باقلاني",
    "-Limit", "10"
]
result = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
print("Search: باقلاني")
print(result.stdout)

args = [
    "powershell.exe",
    "-ExecutionPolicy", "Bypass",
    "-File", "D:\\06. Antigravity\\golden-shamela-mcp\\src\\query.ps1",
    "-Action", "SearchBooks",
    "-Query", "تمهيد",
    "-Limit", "10"
]
result = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
print("Search: تمهيد")
print(result.stdout)

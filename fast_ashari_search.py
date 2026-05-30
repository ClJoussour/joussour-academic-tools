# -*- coding: utf-8 -*-
"""
Fast search inside key Ash'ari books for atheism-related keywords,
writing results directly to a text file and flushing after every write.
"""
import subprocess
import json
import os
import sys

QUERY_SCRIPT = "D:\\06. Antigravity\\golden-shamela-mcp\\src\\query.ps1"
OUTPUT_FILE = "D:\\06. Antigravity\\scratch\\ashari_search_results.txt"

books = {
    # Early Ash'ari
    102794: "اللمع في الرد على أهل الزيغ والبدع - الأشعري",
    740: "رسالة إلى أهل الثغر - الأشعري",
    # Al-Juwayni
    102765: "الشامل في أصول الدين - الجويني",
    # Al-Ghazali
    6322: "الاقتصاد في الاعتقاد - الغزالي",
    # Al-Shahrastani
    1061: "الملل والنحل - الشهرستاني",
    10190: "نهاية الإقدام - الشهرستاني",
    # Al-Razi
    102810: "المطالب العالية - الرازي",
    # Al-Amidi
    9765: "أبكار الأفكار - الآمدي",
    # Al-Iji
    9921: "المواقف - الإيجي",
    # Al-Taftazani
    10050: "شرح المقاصد - التفتازاني",
}

keywords = [
    "الدهرية",
    "الطبائعية",
    "منكري الصانع",
    "حدوث العالم",
    "إثبات الصانع",
    "الملحدة",
    "المعطلة",
    "قدم العالم",
]

def run_query(action, **kwargs):
    args = [
        "powershell.exe", "-ExecutionPolicy", "Bypass",
        "-File", QUERY_SCRIPT,
        "-Action", action
    ]
    for k, v in kwargs.items():
        args += [f"-{k}", str(v)]
    try:
        result = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
        if result.returncode == 0 and result.stdout.strip():
            return json.loads(result.stdout.strip())
    except Exception as e:
        print(f"Error querying {action}: {e}")
    return None

with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    out.write("============================================================\n")
    out.write("ASH'ARI THEOLOGICAL EXTRACTS ON ATHEISM (GOLDEN SHAMELA)\n")
    out.write("============================================================\n\n")
    out.flush()

    for book_id, book_name in books.items():
        out.write(f"\n📖 {book_name} (ID: {book_id})\n")
        out.write("-" * 50 + "\n")
        out.flush()
        
        found_any = False
        for kw in keywords:
            print(f"Searching for '{kw}' in '{book_name}'...")
            data = run_query("SearchPages", BookId=book_id, Query=kw, Limit=5)
            if data:
                results = data if isinstance(data, list) else [data]
                if results:
                    found_any = True
                    out.write(f"\n  🔍 Keyword: «{kw}»\n")
                    for r in results:
                        pid = r.get('page_id', '?')
                        vol = r.get('volume', '?')
                        pg = r.get('page_number', '?')
                        content = r.get('content', '')
                        
                        # Write the full or contextual content
                        out.write(f"    📄 Vol {vol}, Page {pg} (PageID: {pid})\n")
                        out.write(f"    Content:\n{content.strip()}\n")
                        out.write("    " + "."*30 + "\n")
                    out.flush()
        
        if not found_any:
            out.write("  ⚠️ No results found for any keyword in this book.\n")
            out.flush()

print("\nSearch complete! Results written to:", OUTPUT_FILE)

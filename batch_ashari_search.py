# -*- coding: utf-8 -*-
"""
Batch search inside key Ash'ari books for atheism-related keywords.
Outputs structured results for each book+keyword combination.
"""
import subprocess
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

QUERY_SCRIPT = "D:\\06. Antigravity\\golden-shamela-mcp\\src\\query.ps1"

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
    result = subprocess.run(args, capture_output=True, text=True, encoding='utf-8')
    if result.returncode == 0 and result.stdout.strip():
        try:
            data = json.loads(result.stdout.strip())
            return data
        except:
            return None
    return None

# Search each book for each keyword
for book_id, book_name in books.items():
    print(f"\n{'='*80}")
    print(f"📖 {book_name} (ID: {book_id})")
    print(f"{'='*80}")
    
    found_any = False
    for kw in keywords:
        data = run_query("SearchPages", BookId=book_id, Query=kw, Limit=3)
        if data:
            results = data if isinstance(data, list) else [data]
            if results:
                found_any = True
                print(f"\n  🔍 Keyword: «{kw}» → {len(results)} result(s)")
                for r in results:
                    pid = r.get('page_id', '?')
                    vol = r.get('volume', '?')
                    pg = r.get('page_number', '?')
                    content = r.get('content', '')
                    # Find the keyword in context (±100 chars)
                    idx = content.find(kw)
                    if idx >= 0:
                        start = max(0, idx - 80)
                        end = min(len(content), idx + len(kw) + 80)
                        snippet = content[start:end].replace('\r', '').replace('\n', ' ')
                    else:
                        snippet = content[:160].replace('\r', '').replace('\n', ' ')
                    print(f"    📄 Vol {vol}, Page {pg} (PageID: {pid})")
                    print(f"       «...{snippet}...»")
    
    if not found_any:
        print("  ⚠️ No results for any keyword in this book.")

print("\n\n✅ Batch search complete.")

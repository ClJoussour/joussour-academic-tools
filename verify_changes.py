# -*- coding: utf-8 -*-
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

file1_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الأول - الجذور التاريخية والتيارات الفلسفية الكبرى.md"
file2_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثاني - الفلاسفة المعاصرون وأبرز أدلتهم.md"
file3_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\03. فصول المذكرة\الفصل الأول\المبحث الثالث - النقد والتفنيد.md"

def verify():
    print("=== START VERIFICATION ===")
    
    # 1. Verify File 1
    print("\n--- File 1: المبحث الأول ---")
    c1 = open(file1_path, encoding='utf-8').read()
    
    # Deism Check
    if "تيار الربوبية الطبيعية (Deism) كمرحلة انتقالية وسيطة" in c1:
        print("[PASS] Deism expanded section found.")
    else:
        print("[FAIL] Deism expanded section NOT found!")
        
    # Chronological philosophers check
    order = [
        "ديفيد هيوم والشكية التجريبية",
        "إيمانويل كانط وتفكيك الأدلة اللاهوتية",
        "لودفيج فويرباخ ونظرية الإسقاط النفسي",
        "أوغست كونت وإرنست رينان",
        "كارل ماركس والمادية الجدلية",
        "فريدريك نيتشه وموت الإله",
        "جان بول سارتر والوجودية الإلحادية"
    ]
    all_found = True
    positions = []
    for item in order:
        pos = c1.find(item)
        if pos != -1:
            positions.append(pos)
        else:
            print(f"[FAIL] Philosopher section '{item}' NOT found!")
            all_found = False
            
    if all_found:
        if positions == sorted(positions):
            print("[PASS] Classical philosophers are in correct chronological order.")
        else:
            print("[FAIL] Classical philosophers are NOT in correct chronological order!")
            
    # Buckley note tone check
    if "خيار فلسفي محض، بل تشكّل جزئياً كاستجابة للأزمات المعرفية داخل اللاهوت المسيحي" in c1:
        print("[PASS] Buckley note updated for academic tone.")
    else:
        print("[FAIL] Buckley note tone update NOT found!")
        
    # Wikilinks check
    if "[[" in c1:
        print("[FAIL] File 1 still has wikilinks!")
    else:
        print("[PASS] File 1 has zero wikilinks.")
        
        
    # 2. Verify File 2
    print("\n--- File 2: المبحث الثاني ---")
    c2 = open(file2_path, encoding='utf-8').read()
    
    # Draper section check
    if "الحجة التطورية البايزية من الشر" in c2 and "فرضية اللامبالاة الكونية (الصياغة البايزية التطورية)" in c2:
        print("[PASS] Paul Draper evolutionary section expanded.")
    else:
        print("[FAIL] Paul Draper evolutionary section NOT found!")
        
    # Smart section check
    if "ج. ج. سمارت" in c2 and "الإلحاد الفيزيائي المادي" in c2:
        print("[PASS] J.J.C. Smart section found.")
    else:
        print("[FAIL] J.J.C. Smart section NOT found!")
        
    # Everitt section check
    if "نيكولاس إيفريت" in c2 and "نقد الاتساق اللاهوتي والمنظور الكوني" in c2:
        print("[PASS] Nicholas Everitt section found.")
    else:
        print("[FAIL] Nicholas Everitt section NOT found!")
        
    # Wikilinks check
    if "[[" in c2:
        print("[FAIL] File 2 still has wikilinks!")
    else:
        print("[PASS] File 2 has zero wikilinks.")
        
        
    # 3. Verify File 3
    print("\n--- File 3: المبحث الثالث ---")
    c3 = open(file3_path, encoding='utf-8').read()
    
    # Intro tone check
    if "يهدف هذا المبحث إلى فحص الأسس المعرفية للخطاب الإلحادي" in c3:
        print("[PASS] Intro tone updated.")
    else:
        print("[FAIL] Intro tone NOT updated!")
        
    # Skeptical Theism check
    if "مشكلة الشلل الأخلاقي (Moral Paralysis Objection)" in c3 and "معضلة التلاعب والخداع الإلهي (Manipulation & Divine Deception Problem)" in c3:
        print("[PASS] Skeptical Theism critiques (Moral Paralysis & Divine Deception) found.")
    else:
        print("[FAIL] Skeptical Theism critiques NOT found!")
        
    # Theological table check
    if "مقاربة توفيقية/تفسيرية" in c3 and "ابن تيمية" in c3 and "⭐" not in c3:
        print("[PASS] Theological table updated (removed star and updated tone).")
    else:
        print("[FAIL] Theological table update NOT found or contains star!")
        
    # responses to Schellenberg (Dougherty and Moser) check
    if "أطروحة ترينت دورتي" in c3 and "أطروحة بول موزر" in c3:
        print("[PASS] Responses to Schellenberg (Dougherty & Moser) found.")
    else:
        print("[FAIL] Responses to Schellenberg NOT found!")
        
    # Moreland check
    if "حجة الوعي لمورلاند وتفنيد البساطة المادية لأوبي" in c3:
        print("[PASS] J.P. Moreland's consciousness argument section found.")
    else:
        print("[FAIL] Moreland's consciousness argument section NOT found!")
        
    # Wikilinks check
    if "[[" in c3:
        print("[FAIL] File 3 still has wikilinks!")
    else:
        print("[PASS] File 3 has zero wikilinks.")
        
    print("\n=== VERIFICATION FINISHED ===")

if __name__ == "__main__":
    verify()

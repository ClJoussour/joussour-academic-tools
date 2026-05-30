# -*- coding: utf-8 -*-
import os
import re

full_thesis_path = r"D:\مذكرة الإلحاد المعاصر (Obsidian Vault)\المذكرة الكاملة - الإلحاد المعاصر.md"
output_path = r"d:\06. Antigravity\text_violations_report.txt"

if not os.path.exists(full_thesis_path):
    print("File not found")
else:
    try:
        with open(full_thesis_path, "r", encoding="utf-8") as f:
            content = f.read()
            
        # Word count
        words = content.split()
        total_words = len(words)
        
        # Check first-person pronouns
        # أرى, نرى, أظن, نلاحظ, أعتقد, في رأيي, في تقديري
        pronoun_patterns = [
            (r'\bأرى\b', "أرى"),
            (r'\bنرى\b', "نرى"),
            (r'\bأعتقد\b', "أعتقد"),
            (r'\bنلاحظ\b', "نلاحظ"),
            (r'\bفي رأيي\b', "في رأيي"),
            (r'\bفي تقديري\b', "في تقديري")
        ]
        
        pronoun_matches = {}
        for pattern, name in pronoun_patterns:
            matches = re.findall(pattern, content)
            if matches:
                pronoun_matches[name] = len(matches)
                
        # Check academic titles in main text
        # الدكتور, د., البروفسور, أ.د, العلامة
        title_patterns = [
            (r'\bالدكتور\b', "الدكتور"),
            (r'\bالبروفسور\b', "البروفسور"),
            (r'\bالعلامة\b', "العلامة"),
            (r'\bالشيخ\b', "الشيخ")
        ]
        
        title_matches = {}
        for pattern, name in title_patterns:
            # Match in text, but let's see how many times they appear
            matches = re.findall(pattern, content)
            if matches:
                title_matches[name] = len(matches)
                
        with open(output_path, "w", encoding="utf-8") as out:
            out.write(f"=== WORD COUNT AND TEXT AUDIT ===\n")
            out.write(f"Total Words: {total_words}\n")
            out.write(f"Estimated Page Count (at 250 words/page): {total_words / 250:.1f} pages\n\n")
            
            out.write("=== FIRST-PERSON PRONOUN VIOLATIONS (Manual prohibits 'أرى', 'نرى', etc.) ===\n")
            if pronoun_matches:
                for name, count in pronoun_matches.items():
                    out.write(f"- '{name}': {count} occurrences\n")
            else:
                out.write("No first-person pronouns found.\n")
            out.write("\n")
            
            out.write("=== ACADEMIC AND HONORIFIC TITLE VIOLATIONS (Manual prohibits 'الدكتور', 'العلامة', etc.) ===\n")
            if title_matches:
                for name, count in title_matches.items():
                    out.write(f"- '{name}': {count} occurrences\n")
            else:
                out.write("No academic/honorific titles found.\n")
            out.write("\n")
            
        print("Written text violations report successfully.")
    except Exception as e:
        print(f"Error: {e}")

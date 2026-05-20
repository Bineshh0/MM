import os
from pdfminer.high_level import extract_text

units = [
    (r"c:\Users\V16\.gemini\antigravity\scratch\5th sem\MM\Unit6_UserInterfaces\Multimedia_Unit-6.pdf",
     r"c:\Users\V16\.gemini\antigravity\scratch\5th sem\MM\Unit6_UserInterfaces\unit6_text.txt"),
    (r"c:\Users\V16\.gemini\antigravity\scratch\5th sem\MM\Unit7_Abstractions\Multimedia_Unit-7.pdf",
     r"c:\Users\V16\.gemini\antigravity\scratch\5th sem\MM\Unit7_Abstractions\unit7_text.txt"),
    (r"c:\Users\V16\.gemini\antigravity\scratch\5th sem\MM\Unit8_Applications\Multimedia_Unit-8.pdf",
     r"c:\Users\V16\.gemini\antigravity\scratch\5th sem\MM\Unit8_Applications\unit8_text.txt")
]

for pdf_path, txt_path in units:
    print(f"Extracting {pdf_path}...")
    try:
        text = extract_text(pdf_path)
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"Extracted length {len(text)} into {txt_path}")
    except Exception as e:
        print(f"Error on {pdf_path}: {e}")

import fitz  # PyMuPDF
import json

pdf_path = r"c:\Shoyeb\code\catalog\Institutional business catalogue_Feb 26.pdf"
doc = fitz.open(pdf_path)

print(f"Total pages: {len(doc)}")
print("=" * 80)

for page_num in range(len(doc)):
    page = doc[page_num]
    text = page.get_text()
    if text.strip():
        print(f"\n--- PAGE {page_num + 1} ---")
        print(text)
        print("=" * 80)

doc.close()

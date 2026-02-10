
import fitz
import sys

def analyze_pdf(path):
    doc = fitz.open(path)
    for page_num, page in enumerate(doc):
        print(f"--- Page {page_num + 1} ---")
        print(f"Page Rect: {page.rect}")
        # Get all text blocks
        blocks = page.get_text("dict")["blocks"]
        for block in blocks:
            if "lines" in block:
                for line in block["lines"]:
                    for span in line["spans"]:
                        text = span["text"].strip()
                        if text:
                            # Print text and its bounding box (x0, y0, x1, y1)
                            print(f"Bbox: {span['bbox']} | Text: '{text}'")

if __name__ == "__main__":
    analyze_pdf("test_4.pdf")


import pymupdf4llm
import fitz

def check(path):
    print(f"Checking {path}...")
    
    # Method 1: PyMuPDF4LLM
    md = pymupdf4llm.to_markdown(path, margins=(0, 0, 0, 0))
    len_md = len(md)
    print(f"Markdown Length: {len_md}")
    
    # Method 2: Fitz
    doc = fitz.open(path)
    text_fitz = ""
    for page in doc:
        text_fitz += page.get_text()
    len_fitz = len(text_fitz)
    print(f"Fitz Text Length: {len_fitz}")
    
    # Method 3: PyMuPDF4LLM with ignore_graphics
    md_no_gfx = pymupdf4llm.to_markdown(path, margins=(0, 0, 0, 0), ignore_graphics=True)
    len_no_gfx = len(md_no_gfx)
    print(f"Markdown (No Gfx) Length: {len_no_gfx}")

check("test_4.pdf")

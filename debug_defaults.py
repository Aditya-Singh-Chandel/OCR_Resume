
import pymupdf4llm
import fitz

def check_default_margins(path):
    print(f"Checking {path} with DEFAULT margins...")
    # pymupdf4llm default margins: margins=0 (Wait, docs said 0, but acts like 72?)
    # Let's try explicitly not setting it.
    
    strict_md = pymupdf4llm.to_markdown(path) # Defaults?
    doc = fitz.open(path)
    raw_text = "".join([page.get_text() for page in doc])
    
    print(f"Strict Len: {len(strict_md)}")
    print(f"Raw Len: {len(raw_text)}")
    print(f"Ratio: {len(strict_md)/len(raw_text) if len(raw_text) else 0:.2f}")

    # Check for header text "Sonagara"
    print(f"Has 'Sonagara': {'Sonagara' in strict_md}")

check_default_margins("test_4.pdf")
check_default_margins("test_3.pdf")

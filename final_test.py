
import ocr_pymupdf4llm

def test_custom(filename):
    print(f"\nExample Run: {filename}")
    res = ocr_pymupdf4llm.parse_resume(filename)
    print("-" * 20)
    print(res[:2000]) # Print first 2000 chars

# test_custom("test_2.pdf") # Expect OCR fallback
# test_custom("test_3.pdf") # Expect Strict Mode
test_custom("test_4.pdf") # Expect Hybrid Mode

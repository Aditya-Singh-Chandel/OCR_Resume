
import pymupdf4llm
import fitz

def test_file(path):
    print(f"=== Testing {path} ===")
    
    # 1. Strict Mode
    print("--- Strict Mode ---")
    strict_md = pymupdf4llm.to_markdown(path, margins=(0, 0, 0, 0))
    print(f"Length: {len(strict_md)}")
    has_table_strict = "|---" in strict_md
    print(f"Contains Table: {has_table_strict}")
    if has_table_strict:
        # Find first table occurrence
        idx = strict_md.find("|---")
        # Print surrounding context
        print(f"Table Snippet:\n{strict_md[max(0, idx-50):min(len(strict_md), idx+100)]}")

    # 2. Raw Text Mode (Fitz)
    doc = fitz.open(path)
    raw_text = "".join([page.get_text() for page in doc])
    print(f"Raw Text Length: {len(raw_text)}")
    doc.close()

    # 3. Heuristic Check
    ratio = len(strict_md) / len(raw_text) if len(raw_text) > 0 else 0
    print(f"Ratio (MD/Raw): {ratio:.2f}")
    
    triggers_loose = len(strict_md) < len(raw_text) * 0.8
    print(f"Would trigger Loose Mode: {triggers_loose}")

    if triggers_loose:
        print("--- Loose Mode (ignore_graphics=True) ---")
        loose_md = pymupdf4llm.to_markdown(path, margins=(0, 0, 0, 0), ignore_graphics=True)
        print(f"Length: {len(loose_md)}")
        has_table_loose = "|---" in loose_md
        print(f"Contains Table: {has_table_loose}")
        if has_table_loose:
             idx = loose_md.find("|---")
             print(f"Table Snippet:\n{loose_md[max(0, idx-50):min(len(loose_md), idx+100)]}")
        else:
             print("Table structure likely lost.")

test_file("test_2.pdf")
test_file("test_3.pdf")
test_file("test_4.pdf")

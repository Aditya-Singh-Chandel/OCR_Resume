
import pymupdf4llm

def check(name, params):
    print(f"--- Option: {name} ---")
    md = pymupdf4llm.to_markdown("test_4.pdf", **params)
    print(f"Length: {len(md)}")
    has_table = "|---" in md
    print(f"Has Table: {has_table}")
    print(f"First 100 chars: {md[:100].replace(chr(10), ' ')}")

check("Strict (Default)", {"margins": (0, 0, 0, 0)})
check("Strict + force_text", {"margins": (0, 0, 0, 0), "force_text": True})
check("Strict + table=lines", {"margins": (0, 0, 0, 0), "table_strategy": "lines"})
check("Loose (No Graphics)", {"margins": (0, 0, 0, 0), "ignore_graphics": True})
check("Loose + force_text", {"margins": (0, 0, 0, 0), "ignore_graphics": True, "force_text": True})

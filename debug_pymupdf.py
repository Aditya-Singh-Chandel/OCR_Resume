
import pymupdf4llm

def test(params):
    print(f"Testing with params: {params}")
    try:
        md = pymupdf4llm.to_markdown("test_4.pdf", **params)
        print(md[:500]) # Print first 500 chars
    except Exception as e:
        print(f"Error: {e}")

test({"margins": (0, 0, 0, 0), "ignore_images": True})
print("-" * 20)
test({"margins": (0, 0, 0, 0), "ignore_graphics": True})

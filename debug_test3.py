
import pymupdf4llm

print("--- Test 3 Strict ---")
md = pymupdf4llm.to_markdown("test_3.pdf", margins=(0,0,0,0))
print(md[:500])
print("...Middle...")
mid = len(md)//2
print(md[mid:mid+500])

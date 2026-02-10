import pymupdf4llm
import fitz
import os
import re
import ocr_tesseract as ocr  # Import the fallback OCR module (renamed from ocr.py)

def extract_tables_from_markdown(md_text):
    """
    Extracts Markdown tables from text.
    Returns a string containing all tables found, separated by newlines.
    """
    tables = []
    lines = md_text.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        # Detect table start or separator
        if line.startswith('|') and '|---' in line:
            # We found a separator, so we are in a table.
            # Backtrack to find the start (header)
            start = i
            while start > 0 and lines[start-1].strip().startswith('|'):
                start -= 1
            
            # Walk forward to find the end
            end = i
            while end < len(lines) - 1 and lines[end+1].strip().startswith('|'):
                end += 1
            
            # Extract the block
            table_block = '\n'.join(lines[start:end+1])
            tables.append(table_block)
            
            # Move index
            i = end + 1
        else:
            i += 1
    
    if not tables:
        return None
        
    return "\n\n**Structured Tables found in document:**\n\n" + "\n\n".join(tables)

def parse_resume(file_path):
    if not os.path.exists(file_path):
        return "Error: File not found."

    # 1. Try digital extraction first (pymupdf4llm)
    try:
        # Step A: Strict Mode (Default Margins, Layout Analysis)
        # This keeps columns intact (test_3) and formatted tables (test_4/test_1).
        print("  - Attempting Strict Mode extraction...")
        strict_md = pymupdf4llm.to_markdown(file_path) # Default margins
        
        # Step B: Quality Checks
        doc = fitz.open(file_path)
        raw_text_len = sum(len(page.get_text()) for page in doc)
        doc.close()
        
        strict_len = len(strict_md.strip())

        # Check 1: Is Strict Mode empty? (Likely Scanned / test_2 case)
        if strict_len < 50:
             print("  - Strict extraction returned little/no text. Assuming Scanned/Image PDF. Falling back to OCR...")
             # Fallthrough to OCR section
             raise Exception("Empty digital extraction")

        # Check 2: Did we lose significant content? (Likely Header/Margin issue / test_4 case)
        # 0.8 is a heuristic check (Markdown is usually slightly larger/smaller than raw text depending on formatting)
        # test_4 result was 0.66 ratio. test_3 was 0.93.
        ratio = strict_len / raw_text_len if raw_text_len > 0 else 0
        
        if ratio < 0.8:
            print(f"  - Strict extraction missed content (Ratio {ratio:.2f}). Retrying with Loose Mode...")
            
            # Loose Mode: Margins=0, Ignore Graphics (Forces all text extraction)
            loose_md = pymupdf4llm.to_markdown(file_path, margins=(0, 0, 0, 0), ignore_graphics=True)
            
            # If Strict had tables, we MUST preserve them because Loose Mode destroys tables.
            strict_tables = extract_tables_from_markdown(strict_md)
            
            if strict_tables:
                print("  - Preserving tables from Strict Mode + Content from Loose Mode.")
                # Return Loose Text (Full Content) + Strict Tables (Formatted)
                return loose_md + "\n\n" + strict_tables
            else:
                # No tables to save, just return the fuller Loose Mode
                if len(loose_md) > strict_len:
                    return loose_md
                else:
                    return strict_md

        # Default: content looks good
        return strict_md
            
    except Exception as e:
        print(f"  - Digital extraction failed/insufficient: {e}. Falling back to OCR...")

    # 2. Fallback to Image-based OCR (from ocr.py)
    # The ocr module handles Tesseract and Poppler setup automatically on import
    print("  - Running Tesseract OCR...")
    ocr_result = ocr.extract_text(file_path)
    
    return f"**[OCR EXTRACTED CONTENT]**\n\n{ocr_result}"

# Usage
file_name = "test_6.pdf"  # Your resume file
if os.path.exists(file_name):
    print(f"Processing: {file_name}...")
    resume_text = parse_resume(file_name)
    print("-" * 40)
    print(resume_text)
    print("-" * 40)
else:
    print(f"File '{file_name}' not found. Please check the path.")
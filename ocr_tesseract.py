import pytesseract
from PIL import Image
import cv2
import numpy as np
from pdf2image import convert_from_path
import os
import sys

# --- WINDOWS USERS: TESSERACT SETUP ---
# Try to locate tesseract.exe automatically
possible_tesseract_paths = [
    r'C:\Program Files\Tesseract-OCR\tesseract.exe',
    r'C:\Program Files (x86)\Tesseract-OCR\tesseract.exe',
    os.path.join(os.getenv('LOCALAPPDATA', ''), 'Tesseract-OCR', 'tesseract.exe'),
    os.path.join(os.getcwd(), 'tesseract', 'tesseract.exe') # Check local folder
]

tesseract_path = None
for path in possible_tesseract_paths:
    if os.path.exists(path):
        tesseract_path = path
        break

if tesseract_path:
    pytesseract.pytesseract.tesseract_cmd = tesseract_path
    print(f"Using Tesseract at: {tesseract_path}")
else:
    print("WARNING: Tesseract-OCR not found! Please install it.")
    print("Download from: https://github.com/UB-Mannheim/tesseract/wiki")

def preprocess_image(image):
    # Convert PIL image to OpenCV format
    open_cv_image = np.array(image)
    # Convert RGB to BGR
    open_cv_image = open_cv_image[:, :, ::-1].copy()
    
    # Grayscale & Thresholding
    gray = cv2.cvtColor(open_cv_image, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY | cv2.THRESH_OTSU)[1]
    return gray

def extract_text(file_path):
    if not os.path.exists(file_path):
        return "Error: File not found."
        
    ext = os.path.splitext(file_path)[1].lower()
    text_output = ""

    print(f"Processing {file_path}...")

    try:
        if ext == '.pdf':
            # Convert PDF pages to images
            # Check for local poppler installation
            poppler_path = os.path.join(os.getcwd(), "poppler_extracted", "poppler-25.12.0", "Library", "bin")
            if os.path.exists(poppler_path):
                pages = convert_from_path(file_path, 300, poppler_path=poppler_path)
            else:
                # Note: poppler_path arg might be needed on Windows if not in PATH
                pages = convert_from_path(file_path, 300)
                
            for i, page in enumerate(pages):
                print(f"  - Scanning page {i+1}...")
                processed_img = preprocess_image(page)  
                text_output += pytesseract.image_to_string(processed_img) + "\n"
        else:
            # Handle Images (JPG, PNG)
            img = Image.open(file_path)
            processed_img = preprocess_image(img)
            text_output = pytesseract.image_to_string(processed_img)
            
    except Exception as e:
        return f"An error occurred: {str(e)}"

    return text_output

# --- MAIN EXECUTION BLOCK ---
if __name__ == "__main__":
    # 1. Create a dummy resume file name
    target_file = "test.pdf"  # CHANGE THIS to your actual file name
    
    # 2. Check if file exists, if not, warn user
    if not os.path.exists(target_file):
        print(f"⚠️  Please place a file named '{target_file}' in this folder.")
        print("   Or update the 'target_file' variable in the script.")
    else:
        # 3. Run Extraction
        result = extract_text(target_file)
        
        # 4. Print Result
        print("-" * 40)
        print("EXTRACTED TEXT:")
        print("-" * 40)
        print(result)
        print("-" * 40)
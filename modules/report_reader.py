import os
import shutil
import pytesseract
from PIL import Image
from utils.decorators import retry




TESSERACT_PATH = (
    shutil.which("tesseract")                           
    or r'C:\Program Files\Tesseract-OCR\tesseract.exe'  
)

if os.path.exists(TESSERACT_PATH):
    pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
else:
    print("Warning: Tesseract OCR not found. Image/PDF reading will not work.")
    print("         Download from: https://github.com/UB-Mannheim/tesseract/wiki")


@retry(times=2)
def get_content_from_file(filepath: str) -> str:
    """
    Main entry point for extracting text from medical files (PDF or Image).
    Includes validation for file existence and size.
    """
    if not os.path.isfile(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    if os.path.getsize(filepath) == 0:
        raise ValueError("The provided file is empty.")

    ext = os.path.splitext(filepath)[1].lower()

    try:
        if ext == ".pdf":
            return _read_pdf(filepath)
        elif ext in (".jpg", ".jpeg", ".png", ".tiff", ".tif", ".bmp"):
            return _read_image(filepath)
        else:
            raise ValueError(f"File format '{ext}' is not supported.")
    except Exception as e:
      
        raise RuntimeError(f"Failed to process file: {e}")

def _read_pdf(filepath: str) -> str:
    """
    Extracts text from PDF files.
    Falls back to OCR if the PDF contains scanned images instead of text.
    """
    try:
        import pdfplumber
    except ImportError:
        raise ImportError("Dependency missing: 'pdfplumber'. Please run 'pip install pdfplumber'.")

    text_parts = []

    try:
        with pdfplumber.open(filepath) as pdf:
        
            if pdf.metadata.get("Encrypted"):
                raise ValueError("This PDF is encrypted and cannot be processed.")

            if len(pdf.pages) == 0:
                raise ValueError("The PDF contains no pages.")

            for page in pdf.pages:
                t = page.extract_text()
                if t and t.strip():
                    text_parts.append(t)
                else:
                
                    ocr_text = _ocr_pdf_page(page)
                    if ocr_text:
                        text_parts.append(ocr_text)

    except Exception as e:
        raise ValueError(f"PDF structure is corrupted or invalid: {e}")

    result = "\n".join(text_parts).strip()
    if not result:
        raise ValueError("No text could be extracted. Try converting the PDF to a high-quality image.")

    return result

def _ocr_pdf_page(page) -> str:
    """Helper to convert a PDF page to an image and perform OCR."""
    try:
 
        img_data = page.to_image(resolution=200).original
        return pytesseract.image_to_string(img_data, lang="eng")
    except Exception:
        return ""

def _read_image(filepath: str) -> str:
    """Reads text from standalone image files using Tesseract OCR."""
    try:
        img = Image.open(filepath)
    except Exception as e:
        raise ValueError(f"Cannot open image file: {e}")


    w, h = img.size
    if w < 50 or h < 50:
        raise ValueError("Image resolution is too low for accurate analysis.")

    try:
   
        text = pytesseract.image_to_string(img, lang="eng")
    except Exception as e:
        raise RuntimeError(f"OCR Engine failed: {e}")

    if not text.strip():
        raise ValueError("No readable text found. Ensure the report is clear and not blurry.")

    return text
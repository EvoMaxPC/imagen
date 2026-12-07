import pytesseract

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

print("VERSION:", pytesseract.get_tesseract_version())
print("IDIOMAS:", pytesseract.get_languages(config=""))
print("\nEVO OCR: FUNCIONANDO")

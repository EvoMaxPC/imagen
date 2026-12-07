import cv2
import pytesseract
from pathlib import Path

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

image_path = Path(
    r"C:\EVO\evo-ai-player\captures\state_UNKNOWN_20261207_001104.png"
)

print("=" * 55)
print("EVO AI PLAYER - OCR DIAGNOSTIC")
print("=" * 55)

if not image_path.exists():
    print("ERROR: No existe la captura:", image_path)
    raise SystemExit(1)

image = cv2.imread(str(image_path))

if image is None:
    print("ERROR: No se pudo abrir la imagen.")
    raise SystemExit(1)

print("RESOLUCION:", image.shape[1], "x", image.shape[0])

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
gray = cv2.resize(
    gray, None, fx=1.5, fy=1.5,
    interpolation=cv2.INTER_CUBIC
)

variants = [
    ("PSM 3 - Automatic", "--psm 3"),
    ("PSM 6 - Block", "--psm 6"),
    ("PSM 11 - Sparse", "--psm 11"),
]

for name, config in variants:
    print("\n" + "=" * 45)
    print(name)
    print("=" * 45)

    text = pytesseract.image_to_string(
        gray,
        lang="eng+spa",
        config=config
    )

    print(text[:5000] if text.strip() else "[SIN TEXTO DETECTADO]")

print("\nDIAGNOSTICO FINALIZADO")

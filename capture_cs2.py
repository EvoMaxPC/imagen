import time
import cv2
import mss
import numpy as np
import win32gui
import pytesseract
from pathlib import Path

pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

output = Path(r"C:\EVO\evo-ai-player\captures")
output.mkdir(exist_ok=True)

hwnd = win32gui.FindWindow(None, "Counter-Strike 2")

if not hwnd:
    raise SystemExit("[ERROR] No se encontro CS2")

if win32gui.IsIconic(hwnd):
    raise SystemExit("[ERROR] CS2 esta minimizado")

left, top, right, bottom = win32gui.GetWindowRect(hwnd)

region = {
    "left": left,
    "top": top,
    "width": right - left,
    "height": bottom - top
}

print("===== EVO GAME CAPTURE =====")
print("VENTANA:", region)

time.sleep(1)

with mss.MSS() as sct:
    shot = np.array(sct.grab(region))

image = cv2.cvtColor(shot, cv2.COLOR_BGRA2BGR)

path = output / "evo_cs2_capture.png"
cv2.imwrite(str(path), image)

print("CAPTURA:", path)
print("RESOLUCION:", image.shape[1], "x", image.shape[0])

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

text = pytesseract.image_to_string(
    gray,
    lang="eng+spa",
    config="--psm 11"
)

print("\n===== OCR DE CS2 =====")
print(text if text.strip() else "[SIN TEXTO DETECTADO]")
print("\nCAPTURA FINALIZADA")

import time
import cv2
import dxcam
import numpy as np
from pathlib import Path

output = Path(r"C:\EVO\evo-ai-player\captures")
output.mkdir(exist_ok=True)

print("=" * 55)
print("       EVO AI PLAYER - DIRECTX CAPTURE TEST")
print("=" * 55)

camera = dxcam.create(output_color="BGR")

if camera is None:
    raise SystemExit("[ERROR] No se pudo inicializar DXcam")

print("[DXCAM] CAMARA INICIALIZADA")

frame = None

for attempt in range(10):
    frame = camera.grab()

    if frame is not None:
        break

    time.sleep(0.2)

if frame is None:
    print("[ERROR] No se recibieron fotogramas.")
    raise SystemExit(1)

path = output / "evo_dxcam_test.png"
cv2.imwrite(str(path), frame)

print("[OK] CAPTURA GUARDADA:", path)
print("[RESOLUCION]:", frame.shape[1], "x", frame.shape[0])
print("[PIXEL MINIMO]:", int(frame.min()))
print("[PIXEL MAXIMO]:", int(frame.max()))
print("[PROMEDIO]:", round(float(frame.mean()), 2))
print("[DESVIACION]:", round(float(frame.std()), 2))

camera.stop() if camera.is_capturing else None

print("[EVO] PRUEBA FINALIZADA")

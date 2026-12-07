import time
import ctypes
from pathlib import Path
from datetime import datetime

import cv2
import dxcam
import numpy as np
import psutil
import win32gui
import win32process

PROJECT = Path(r"C:\EVO\evo-ai-player")
OUTPUT = PROJECT / "captures" / "live_test"
OUTPUT.mkdir(parents=True, exist_ok=True)

INTERVAL = 2.0
POLL_INTERVAL = 0.15

def is_cs2_foreground():
    hwnd = win32gui.GetForegroundWindow()

    if not hwnd:
        return False

    try:
        _, pid = win32process.GetWindowThreadProcessId(hwnd)
        return psutil.Process(pid).name().lower() == "cs2.exe"
    except (psutil.Error, win32gui.error):
        return False

print("=" * 60)
print("             EVO AI PLAYER - LIVE VISION")
print("=" * 60)
print("[EVO] Inicializando DXcam...")

camera = dxcam.create(output_color="BGR")

if camera is None:
    raise SystemExit("[ERROR] No se pudo inicializar DXcam.")

print("[OK] DXcam inicializado.")
print("[EVO] Esperando a que CS2 esté en primer plano.")
print("[EVO] Abrí CS2. La captura comenzará automáticamente.")
print("[EVO] Para detener: Ctrl+C desde PowerShell.")
print("-" * 60)

active = False
last_capture = 0
capture_count = 0
last_frame = None

try:
    while True:
        if not is_cs2_foreground():
            if active:
                print("[EVO] CS2 en segundo plano. CAPTURA EN PAUSA.")
                active = False

            time.sleep(POLL_INTERVAL)
            continue

        if not active:
            print("[EVO] CS2 en primer plano. VISION ACTIVA.")
            active = True
            last_capture = 0

        now = time.monotonic()

        if now - last_capture >= INTERVAL:
            frame = camera.grab()

            if frame is None:
                print("[VISION] DXcam no entregó un fotograma.")
            else:
                height, width = frame.shape[:2]
                mean = float(frame.mean())
                deviation = float(frame.std())

                capture_count += 1
                last_frame = frame

                latest = OUTPUT / "cs2_live.png"
                cv2.imwrite(str(latest), frame)

                if capture_count == 1:
                    first = OUTPUT / "cs2_first.png"
                    cv2.imwrite(str(first), frame)

                print(
                    f"[VISION] Captura #{capture_count} | "
                    f"{width}x{height} | "
                    f"media={mean:.2f} | "
                    f"desviacion={deviation:.2f}"
                )

                if deviation < 2:
                    print("[AVISO] Imagen prácticamente uniforme. "
                          "Puede ser una captura negra.")
                else:
                    print("[OK] Fotograma con variación visual.")

            last_capture = now

        time.sleep(0.02)

except KeyboardInterrupt:
    print("\n[EVO] Deteniendo captura...")

finally:
    print("[EVO] Capturas realizadas:", capture_count)
    print("[EVO] Archivos:", OUTPUT)
    print("[EVO] Sesión finalizada.")

import time
import cv2
import mss
import numpy as np
import win32gui
import win32process
import win32api
import psutil
from pathlib import Path

OUTPUT = Path(r"C:\EVO\evo-ai-player\captures")
OUTPUT.mkdir(exist_ok=True)

print("=" * 50)
print("       EVO AI PLAYER - FOREGROUND VISION")
print("=" * 50)
print("Esperando que CS2 este en primer plano...")
print("ESC = Salir")

previous_state = False
frames = 0
last_save = 0

with mss.MSS() as sct:
    while True:
        if win32api.GetAsyncKeyState(0x1B) & 0x8000:
            break

        active_hwnd = win32gui.GetForegroundWindow()
        is_cs2 = False

        if active_hwnd:
            try:
                _, pid = win32process.GetWindowThreadProcessId(
                    active_hwnd
                )
                is_cs2 = psutil.Process(pid).name().lower() == "cs2.exe"
            except (psutil.Error, OSError):
                pass

        if is_cs2:
            left, top, right, bottom = win32gui.GetWindowRect(
                active_hwnd
            )

            width = right - left
            height = bottom - top

            if width > 300 and height > 200:
                region = {
                    "left": left,
                    "top": top,
                    "width": width,
                    "height": height
                }

                image = np.array(sct.grab(region))
                image = cv2.cvtColor(
                    image, cv2.COLOR_BGRA2BGR
                )

                frames += 1

                if not previous_state:
                    print("[EVO] CS2 EN PRIMER PLANO. VISION ACTIVA.")

                if time.time() - last_save >= 2:
                    path = OUTPUT / "evo_cs2_live.png"
                    cv2.imwrite(str(path), image)
                    last_save = time.time()

                    print(
                        f"[VISION] {frames} capturas | "
                        f"{width}x{height}"
                    )

                previous_state = True
            else:
                previous_state = False
        else:
            if previous_state:
                print("[EVO] CS2 EN SEGUNDO PLANO. VISION EN PAUSA.")
            previous_state = False

        time.sleep(0.03)

print("[EVO] SISTEMA CERRADO.")

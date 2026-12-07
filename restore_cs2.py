import time
import win32gui
import win32con

title = "Counter-Strike 2"
hwnd = win32gui.FindWindow(None, title)

if not hwnd:
    print("[ERROR] No se encontro la ventana de CS2.")
    raise SystemExit(1)

print("[ANTES]", win32gui.GetWindowRect(hwnd))
print("[MINIMIZADA]", win32gui.IsIconic(hwnd))

win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
time.sleep(2)

try:
    win32gui.SetForegroundWindow(hwnd)
except Exception as e:
    print("[AVISO] No se pudo dar el foco:", e)

time.sleep(2)

print("[DESPUES]", win32gui.GetWindowRect(hwnd))
print("[MINIMIZADA]", win32gui.IsIconic(hwnd))
print("[VISIBLE]", win32gui.IsWindowVisible(hwnd))

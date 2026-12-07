import win32gui
import win32process
import psutil

hwnd = win32gui.FindWindow(None, "Counter-Strike 2")

if not hwnd:
    print("CS2 NO ENCONTRADO")
    raise SystemExit(1)

_, pid = win32process.GetWindowThreadProcessId(hwnd)
p = psutil.Process(pid)

print("===== CS2 DISPLAY DIAGNOSTIC =====")
print("PID:", pid)
print("PROCESS:", p.name())
print("WINDOW RECT:", win32gui.GetWindowRect(hwnd))
print("CLIENT RECT:", win32gui.GetClientRect(hwnd))
print("FOREGROUND:", win32gui.GetForegroundWindow() == hwnd)
print("STYLE:", hex(win32gui.GetWindowLong(hwnd, -16)))
print("EXSTYLE:", hex(win32gui.GetWindowLong(hwnd, -20)))
print("CLASS:", win32gui.GetClassName(hwnd))

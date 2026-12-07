import ctypes
import psutil
import win32gui
import win32process

print("===== EVO WINDOW DETECTOR =====")

def inspect(hwnd, _):
    if not win32gui.IsWindowVisible(hwnd):
        return

    title = win32gui.GetWindowText(hwnd)

    if not title.strip():
        return

    _, pid = win32process.GetWindowThreadProcessId(hwnd)

    try:
        process = psutil.Process(pid)
        name = process.name()
    except:
        name = "UNKNOWN"

    rect = win32gui.GetWindowRect(hwnd)
    width = rect[2] - rect[0]
    height = rect[3] - rect[1]

    print(f"\nVENTANA: {title}")
    print(f"PROCESO: {name}")
    print(f"PID: {pid}")
    print(f"RESOLUCION: {width}x{height}")
    print(f"POSICION: {rect}")

win32gui.EnumWindows(inspect, None)

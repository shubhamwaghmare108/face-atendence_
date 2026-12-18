import platform
import os

SYSTEM = platform.system()


def success_sound():
    try:
        if SYSTEM == "Windows":
            import winsound
            winsound.Beep(1000, 200)
        else:
            print("\a")
    except Exception:
        pass


def error_sound():
    try:
        if SYSTEM == "Windows":
            import winsound
            winsound.Beep(400, 400)
        else:
            print("\a")
    except Exception:
        pass
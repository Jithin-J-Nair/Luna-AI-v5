"""gui/glasswin.py — Windows acrylic / dark glass backdrop for the main window.

UI-only. Enables a real system blur behind the client so the HUD reads as
tinted glass instead of a flat opaque box. Falls back silently elsewhere.
"""
from __future__ import annotations

import sys


def enable_dark_glass(window) -> bool:
    """Ask Windows for an acrylic/mica backdrop + dark title bar.

    Returns True when the OS accepted the request. Safe to call more than once
    (e.g. after show()). Never raises into the HUD.
    """
    if sys.platform != "win32":
        return False
    try:
        import ctypes
        from ctypes import wintypes

        hwnd = int(window.winId())
        dwm = ctypes.windll.dwmapi

        dark = wintypes.BOOL(1)
        for attr in (20, 19):  # DWMWA_USE_IMMERSIVE_DARK_MODE (+ legacy)
            try:
                dwm.DwmSetWindowAttribute(
                    hwnd, attr, ctypes.byref(dark), ctypes.sizeof(dark)
                )
            except Exception:
                pass

        # Win11: DWMWA_SYSTEMBACKDROP_TYPE = 38; 3 = Acrylic.
        backdrop = ctypes.c_int(3)
        ok = dwm.DwmSetWindowAttribute(
            hwnd, 38, ctypes.byref(backdrop), ctypes.sizeof(backdrop)
        )
        if int(ok) != 0:
            class AccentPolicy(ctypes.Structure):
                _fields_ = [
                    ("AccentState", ctypes.c_int),
                    ("AccentFlags", ctypes.c_int),
                    ("GradientColor", ctypes.c_uint),
                    ("AnimationId", ctypes.c_int),
                ]

            class WinCompAttrData(ctypes.Structure):
                _fields_ = [
                    ("Attribute", ctypes.c_int),
                    ("Data", ctypes.POINTER(ctypes.c_int)),
                    ("SizeOfData", ctypes.c_size_t),
                ]

            accent = AccentPolicy()
            accent.AccentState = 4  # ACCENT_ENABLE_ACRYLICBLURBEHIND
            accent.GradientColor = 0xCC0e0e0e  # AABBGGRR — token --card depth
            data = WinCompAttrData()
            data.Attribute = 19
            data.SizeOfData = ctypes.sizeof(accent)
            data.Data = ctypes.cast(
                ctypes.pointer(accent), ctypes.POINTER(ctypes.c_int)
            )
            ctypes.windll.user32.SetWindowCompositionAttribute(
                hwnd, ctypes.byref(data)
            )
        return True
    except Exception:
        return False

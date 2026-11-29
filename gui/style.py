"""gui/style.py — type, colour mixing, shapes, button styles.

Design tokens drive colour (theme.C) and radius. Type prefers DM Sans from
assets/fonts; Cascadia/Geist Mono for figures. HiDPI: prefer antialias +
no hinting so stems stay smooth at fractional DPR (1.25 / 1.5).
"""
from __future__ import annotations

from pathlib import Path

from PyQt6.QtCore import QPointF, QRectF
from PyQt6.QtGui import QColor, QFont, QFontDatabase, QPolygonF

from gui.theme import C, BASE_DIR

_FONTS_DIR = BASE_DIR / "assets" / "fonts"
_fonts_loaded = False
_resolved_display: list[str] | None = None
_resolved_mono: list[str] | None = None


def ensure_fonts() -> None:
    """Register bundled faces once; resolve real family names Qt reports."""
    global _fonts_loaded, _resolved_display, _resolved_mono
    if _fonts_loaded:
        return
    _fonts_loaded = True
    found: list[str] = []
    if _FONTS_DIR.is_dir():
        for path in sorted(_FONTS_DIR.glob("*.ttf")):
            try:
                fid = QFontDatabase.addApplicationFont(str(path))
                if fid >= 0:
                    found.extend(QFontDatabase.applicationFontFamilies(fid))
            except Exception:
                pass
    # Prefer exact registered names; never the broken "DM Sans 9pt 14pt" optical slices.
    display = []
    for name in found:
        if name == "DM Sans" or name.startswith("DM Sans "):
            if "9pt" in name:
                continue
            if name not in display:
                display.append(name)
    if "DM Sans" not in display:
        display = ["DM Sans"] + display
    mono = [n for n in found if "Geist" in n or "Mono" in n]
    _resolved_display = display + ["Segoe UI Variable", "Segoe UI", "SF Pro Text",
                                   "Helvetica Neue", "Arial"]
    _resolved_mono = (mono or ["Cascadia Mono", "Consolas", "SF Mono", "Menlo"]) + [
        "Cascadia Mono", "Consolas", "Courier New"
    ]


def _display_families() -> list[str]:
    ensure_fonts()
    return _resolved_display or DISPLAY_FAMILIES


def _mono_families() -> list[str]:
    ensure_fonts()
    return _resolved_mono or MONO_FAMILIES


DISPLAY_FAMILIES = ["DM Sans", "Segoe UI Variable", "Segoe UI", "SF Pro Text",
                    "Helvetica Neue", "Arial"]
MONO_FAMILIES = ["Cascadia Mono", "Consolas", "SF Mono", "Menlo", "Courier New"]
DISPLAY_CSS = ("'DM Sans', 'Segoe UI Variable', 'Segoe UI', 'SF Pro Text', "
               "'Helvetica Neue', Arial, sans-serif")
MONO_CSS = "'Cascadia Mono', 'Consolas', 'SF Mono', monospace"

# Token --radius: 1rem ≈ 16px.
GLASS_RADIUS = 16


def _finish_font(f: QFont) -> QFont:
    # Fractional DPR (1.5): full hinting snaps stems to a coarse grid → pixelation.
    f.setHintingPreference(QFont.HintingPreference.PreferNoHinting)
    f.setStyleStrategy(
        QFont.StyleStrategy.PreferAntialias
        | QFont.StyleStrategy.PreferQuality
        | QFont.StyleStrategy.NoSubpixelAntialias
    )
    return f


def _apply_weight(f: QFont, weight) -> None:
    if weight is None:
        return
    try:
        if int(getattr(weight, "value", weight)) < 0:
            return
    except (TypeError, ValueError):
        return
    f.setWeight(weight)


def hud_font(size: float, weight=None, italic: bool = False) -> QFont:
    f = QFont()
    f.setFamilies(_display_families())
    f.setPointSizeF(float(size) + 0.5)
    _apply_weight(f, weight)
    f.setItalic(bool(italic))
    return _finish_font(f)


def mono_font(size: float, weight=None) -> QFont:
    f = QFont()
    f.setFamilies(_mono_families())
    f.setPointSizeF(float(size))
    _apply_weight(f, weight)
    return _finish_font(f)


def px_font(px: float, weight=QFont.Weight.Normal, mono: bool = False,
            spacing: float = 0.0) -> QFont:
    """Pixel-sized face for painted widgets. Prefer point sizes via hud_font
    when possible — pixel sizes fight HiDPI if the paint target is 1×."""
    f = QFont()
    f.setFamilies(_mono_families() if mono else _display_families())
    # Keep fractional pixel sizes so 1.5× DPR can rasterize cleanly.
    f.setPixelSize(max(1, int(round(float(px)))))
    _apply_weight(f, weight)
    if spacing:
        f.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, float(spacing))
    return _finish_font(f)


def blend(col, a: float, base=None) -> QColor:
    col, bg = QColor(col), QColor(base if base is not None else C.BG)
    k = max(0.0, min(1.0, float(a)))
    return QColor(int(bg.red() + (col.red() - bg.red()) * k),
                  int(bg.green() + (col.green() - bg.green()) * k),
                  int(bg.blue() + (col.blue() - bg.blue()) * k))


def with_alpha(col, a: float) -> QColor:
    c = QColor(col)
    c.setAlphaF(max(0.0, min(1.0, float(a))))
    return c


def chamfer(r: QRectF, cut: float, corners=("tl", "br")) -> QPolygonF:
    x0, y0, x1, y1 = r.left(), r.top(), r.right(), r.bottom()
    pts = [QPointF(x0 + cut, y0)] if "tl" in corners else [QPointF(x0, y0)]
    pts += ([QPointF(x1 - cut, y0), QPointF(x1, y0 + cut)] if "tr" in corners
            else [QPointF(x1, y0)])
    pts += ([QPointF(x1, y1 - cut), QPointF(x1 - cut, y1)] if "br" in corners
            else [QPointF(x1, y1)])
    pts += ([QPointF(x0 + cut, y1), QPointF(x0, y1 - cut)] if "bl" in corners
            else [QPointF(x0, y1)])
    if "tl" in corners:
        pts.append(QPointF(x0, y0 + cut))
    return QPolygonF(pts)


def slant(r: QRectF, skew: float = 10.0) -> QPolygonF:
    x0, y0, x1, y1 = r.left(), r.top(), r.right(), r.bottom()
    s = float(skew)
    return QPolygonF([
        QPointF(x0 + s, y0), QPointF(x1, y0),
        QPointF(x1 - s, y1), QPointF(x0, y1),
    ])


def glass_panel_css(radius: int | None = None) -> str:
    r = GLASS_RADIUS if radius is None else int(radius)
    return f"""
        background: {C.PANEL};
        color: {C.TEXT};
        border: 1px solid {C.BORDER_B};
        border-radius: {r}px;
    """


def btn_css(kind: str = "dim", align: str = "left") -> str:
    pad = "padding: 0 14px;" if align == "left" else "padding: 0 10px;"
    base = f"text-align: {align}; {pad} border-radius: {GLASS_RADIUS - 4}px;"
    if kind == "primary":
        # --primary on dark is near-white fill, dark label (--primary-foreground).
        return f"""
            QPushButton {{ background: {C.PRI}; color: {C.BG};
                border: 1px solid {C.PRI}; {base} }}
            QPushButton:hover {{ background: {C.WHITE}; color: {C.DARK}; }}
            QPushButton:pressed {{ background: {C.TEXT_MED}; color: {C.DARK}; }}
            QPushButton:disabled {{ color: {C.TEXT_DIM}; background: {C.PANEL2};
                border-color: {C.BORDER}; }}"""
    if kind == "on":
        return f"""
            QPushButton {{ background: {C.PANEL2}; color: {C.GREEN};
                border: 1px solid {C.GREEN}; {base} }}
            QPushButton:hover {{ color: {C.WHITE}; border-color: {C.GREEN}; }}
            QPushButton:disabled {{ color: {C.TEXT_DIM}; border-color: {C.BORDER}; }}"""
    if kind == "choice":
        return f"""
            QPushButton {{ background: {C.PANEL}; color: {C.TEXT};
                border: 1px solid {C.BORDER_B}; {base} }}
            QPushButton:hover {{ color: {C.WHITE}; border-color: {C.PRI};
                background: {C.PANEL2}; }}"""
    return f"""
        QPushButton {{ background: {C.PANEL2}; color: {C.TEXT_MED if kind == 'dim' else C.TEXT_DIM};
            border: 1px solid {C.BORDER}; {base} }}
        QPushButton:hover {{ color: {C.TEXT}; border-color: {C.BORDER_B};
            background: {C.PANEL}; }}
        QPushButton:pressed {{ background: {C.PRI_GHO}; }}
        QPushButton:disabled {{ color: {C.TEXT_DIM}; border-color: {C.BORDER}; }}"""


def scroll_css() -> str:
    return f"""
        QScrollBar:vertical {{ background: transparent; width: 8px; border: none; margin: 4px 0; }}
        QScrollBar::handle:vertical {{ background: {C.BORDER_B}; min-height: 28px;
            border-radius: 4px; }}
        QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {{ height: 0; }}
        QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {{ background: transparent; }}
    """

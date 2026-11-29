"""gui/shield_paint.py — premium dark stage + voice-core paint helpers.

Token language from the app's design system (dark neutrals, indigo energy,
soft radius). JARVIS concept: a quiet laboratory OS with one luminous core
and floating glass modules — not a busy cyan HUD skin.
"""
from __future__ import annotations

import math

from PyQt6.QtCore import QLineF, QPointF, QRectF, Qt
from PyQt6.QtGui import QBrush, QColor, QLinearGradient, QPainter, QPainterPath, QPen, QRadialGradient

from gui.style import GLASS_RADIUS, blend, with_alpha
from gui.theme import C, qcol


def _round_path(r: QRectF, radius: float) -> QPainterPath:
    path = QPainterPath()
    path.addRoundedRect(r, radius, radius)
    return path


def paint_stage(p: QPainter, W: int, H: int) -> None:
    """Deep laboratory void — content layer. Soft indigo bloom under the core."""
    p.fillRect(0, 0, W, H, qcol(C.DARK))
    # Subtle vertical atmosphere (not flat black).
    g = QLinearGradient(0, 0, 0, H)
    g.setColorAt(0.0, blend(C.PRI, 0.04, C.DARK))
    g.setColorAt(0.45, qcol(C.BG))
    g.setColorAt(1.0, blend(C.PRI, 0.03, C.DARK))
    p.fillRect(0, 0, W, H, QBrush(g))
    # Core bloom — the room's only light source.
    cx, cy = W * 0.50, H * 0.42
    R = min(W, H) * 0.55
    bloom = QRadialGradient(cx, cy, R)
    bloom.setColorAt(0.0, with_alpha(C.PRI, 0.16))
    bloom.setColorAt(0.35, with_alpha(C.PRI, 0.05))
    bloom.setColorAt(0.7, with_alpha(C.PRI, 0.015))
    bloom.setColorAt(1.0, with_alpha(C.PRI, 0.0))
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QBrush(bloom))
    p.drawEllipse(QPointF(cx, cy), R, R)


# Back-compat name used by GlassRoot / HudCanvas.
paint_carbon = paint_stage


def paint_ring_field(p: QPainter, cx: float, cy: float, R: float,
                     labels: tuple[str, ...] = ()) -> None:
    """Refined arc-reactor rings — few, luminous, intentional."""
    # Soft core disc.
    core = QRadialGradient(cx, cy, R * 0.22)
    core.setColorAt(0.0, with_alpha(C.PRI, 0.40))
    core.setColorAt(0.5, with_alpha(C.PRI, 0.12))
    core.setColorAt(1.0, with_alpha(C.PRI, 0.0))
    p.setPen(Qt.PenStyle.NoPen)
    p.setBrush(QBrush(core))
    p.drawEllipse(QPointF(cx, cy), R * 0.22, R * 0.22)

    p.setBrush(Qt.BrushStyle.NoBrush)
    # Three primary rings + one hairline outer.
    for fr, a, w in (
        (0.32, 0.35, 1.0),
        (0.52, 0.55, 1.6),
        (0.72, 0.28, 1.0),
        (0.92, 0.18, 1.0),
    ):
        p.setPen(QPen(blend(C.PRI, a), w))
        p.drawEllipse(QPointF(cx, cy), R * fr, R * fr)

    # Sparse ticks on the mid ring only.
    outer = R * 0.72
    p.setPen(QPen(blend(C.PRI, 0.40), 1.1))
    for i in range(0, 360, 12):
        ang = math.radians(i - 90)
        ca, sa = math.cos(ang), math.sin(ang)
        long = i % 60 == 0
        r0 = outer * (0.88 if long else 0.94)
        p.drawLine(QLineF(cx + ca * r0, cy + sa * r0,
                          cx + ca * outer, cy + sa * outer))

    # Two arc accents (exploded widget language, restrained).
    p.setPen(QPen(qcol(C.PRI), 2.0))
    box = QRectF(cx - R * 0.72, cy - R * 0.72, R * 1.44, R * 1.44)
    for start, span in ((-40, 55), (140, 45)):
        p.drawArc(box, int(start * 16), int(span * 16))

    # Satellite nodes — quiet status points.
    if labels:
        n = len(labels)
        for i, lab in enumerate(labels[:6]):
            ang = math.radians(-90 + i * (360 / n))
            ca, sa = math.cos(ang), math.sin(ang)
            x, y = cx + ca * R * 0.92, cy + sa * R * 0.92
            p.setPen(Qt.PenStyle.NoPen)
            p.setBrush(QBrush(blend(C.PRI, 0.35)))
            p.drawEllipse(QPointF(x, y), 3.5, 3.5)
            p.setBrush(QBrush(qcol(C.PRI)))
            p.drawEllipse(QPointF(x, y), 1.6, 1.6)
            p.setPen(QPen(blend(C.TEXT_MED, 0.9)))
            lx = x + ca * 12 - 22
            ly = y + sa * 12 - 6
            p.drawText(QRectF(lx, ly, 52, 12), Qt.AlignmentFlag.AlignCenter, lab)


def paint_float_shadow(p: QPainter, rect: QRectF, radius: float = GLASS_RADIUS) -> None:
    """Soft drop — token shadow (y:1 blur:3 opacity:0.1), slightly amplified for depth."""
    for i, (dy, a) in enumerate(((6, 0.14), (3, 0.10), (1, 0.06))):
        s = QRectF(rect.x(), rect.y() + dy, rect.width(), rect.height())
        p.setPen(Qt.PenStyle.NoPen)
        p.setBrush(QBrush(with_alpha("#000000", a)))
        p.drawRoundedRect(s, radius, radius)


def paint_module_plate(p: QPainter, W: int, H: int, cut: float = 16,
                       skew: float = 0.0) -> object:
    """Floating glass module — soft radius, translucent fill over the stage.

    `cut` / `skew` kept for call-site compatibility; plates are always rounded.
    """
    del cut, skew
    r = float(GLASS_RADIUS)
    pad = 2.0
    rect = QRectF(pad, pad, W - pad * 2, H - pad * 2)
    paint_float_shadow(p, rect, r)

    # Elevated glass fill (functional layer over content).
    g = QLinearGradient(0, 0, 0, H)
    g.setColorAt(0.0, blend(C.WHITE, 0.06, C.PANEL))
    g.setColorAt(0.4, qcol(C.PANEL))
    g.setColorAt(1.0, blend(C.PRI, 0.04, C.PANEL))
    p.setBrush(QBrush(g))
    p.setPen(QPen(blend(C.BORDER_B, 0.55), 1.0))
    p.drawRoundedRect(rect, r, r)

    # Inner hairline highlight (top edge).
    p.setPen(QPen(with_alpha(C.WHITE, 0.08), 1.0))
    p.drawLine(QLineF(rect.left() + r, rect.top() + 1,
                      rect.right() - r, rect.top() + 1))

    # Accent lip — brand color reserved for the leading edge only.
    p.setPen(QPen(blend(C.PRI, 0.75), 2.0))
    p.drawLine(QLineF(rect.left() + 1, rect.top() + r,
                      rect.left() + 1, rect.bottom() - r))
    return rect

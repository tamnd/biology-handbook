"""Helpers of the figures of F7, Chapter 4, "Safe and correct". One unit of a drawing is one inch on the page.

The small drawings (door, flame, box, clock, glove, tube, sheet of paper) come back in several figures, so that a
reader who has met one of them knows it again."""

import math

import numpy as np
from bhb.figlib import BACK, tint

CODE = "F7"
WALL = tint("muted", 0.86)
SHADE = tint("muted", 0.62)
WOOD = "#EBD9BC"
GLASS = "#E3EEF7"
LIQUID = "#9CC3E0"
FIRE = "#F2B33D"
PAPER = "#FFFDF4"
GLOVE = "#8FCBB0"


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def box(c, x0, y0, x1, y1, fill="white", color="ink", width=0.9, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, **kw)


def flame(c, x, y, s=1.0):
    """A flame that stands on (x, y), 0.42 s high."""
    out = [(0, 0), (0.12, 0.04), (0.155, 0.15), (0.1, 0.25), (0.05, 0.32), (0.03, 0.42), (-0.04, 0.33), (-0.1, 0.24),
           (-0.15, 0.14), (-0.11, 0.04)]
    c.spline([(x + s * u, y + s * v) for u, v in out], closed=True, fill=FIRE, color="ink", width=0.9)
    inn = [(0, 0.03), (0.06, 0.08), (0.05, 0.16), (0, 0.23), (-0.06, 0.15), (-0.06, 0.07)]
    c.spline([(x + s * u, y + s * v) for u, v in inn], closed=True, fill="#FBE3A6", color="#C98A1B", width=0.6)


def drop(c, x, y, s=1.0, fill=LIQUID):
    """A drop of water that stands on (x, y), 0.36 s high."""
    out = [(0, 0), (0.09, 0.035), (0.115, 0.12), (0.06, 0.23), (0, 0.36), (-0.06, 0.23), (-0.115, 0.12), (-0.09, 0.035)]
    c.spline([(x + s * u, y + s * v) for u, v in out], closed=True, fill=fill, color="ink", width=0.9)


def cross(c, x, y, r=0.2, color="accent", width=2.0):
    c.segment((x - r, y - r), (x + r, y + r), color=color, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=color, width=width)


def clock(c, x, y, r=0.2):
    c.circle((x, y), r, fill="white", color="ink", width=1.0)
    for k in range(12):
        a = math.radians(30 * k)
        u = np.array([math.sin(a), math.cos(a)])
        c.segment(np.array([x, y]) + 0.84 * r * u, np.array([x, y]) + 0.95 * r * u, color="ink", width=0.6)
    c.segment((x, y), (x, y + 0.7 * r), color="ink", width=1.0)
    c.segment((x, y), (x + 0.42 * r, y - 0.25 * r), color="ink", width=1.3)


def glove(c, x, y, s=1.0, fill=GLOVE):
    """A glove with the fingers up, its cuff on (x, y), 0.6 s high."""
    out = [(-0.13, 0.12), (-0.135, 0.3), (-0.14, 0.44), (-0.105, 0.47), (-0.075, 0.44), (-0.07, 0.33), (-0.06, 0.52),
           (-0.03, 0.555), (0.0, 0.52), (0.0, 0.34), (0.015, 0.5), (0.045, 0.53), (0.07, 0.5), (0.068, 0.33),
           (0.09, 0.41), (0.12, 0.43), (0.14, 0.4), (0.135, 0.25), (0.13, 0.12)]
    thumb = [(-0.12, 0.13), (-0.2, 0.22), (-0.255, 0.3), (-0.225, 0.335), (-0.18, 0.31), (-0.125, 0.25)]
    c.spline([(x + s * u, y + s * v) for u, v in thumb], closed=True, fill=fill, color="ink", width=0.9)
    c.polyline([(x + s * u, y + s * v) for u, v in out], closed=True, fill=fill, color="ink", width=0.9)
    box(c, x - 0.145 * s, y, x + 0.145 * s, y + 0.12 * s, fill=fill)


def bottle(c, x, y, s=1.0, cap=True):
    """A bottle with a drop on its label, standing on (x, y), 0.8 s high with its cap."""
    out = [(-0.17, 0), (0.17, 0), (0.17, 0.45), (0.07, 0.58), (0.07, 0.68), (-0.07, 0.68), (-0.07, 0.58), (-0.17, 0.45)]
    c.polyline([(x + s * u, y + s * v) for u, v in out], closed=True, fill=LIQUID, color="ink", width=1.0)
    box(c, x - 0.13 * s, y + 0.09 * s, x + 0.13 * s, y + 0.39 * s, fill="white", width=0.6)
    drop(c, x, y + 0.13 * s, 0.62 * s, fill="accent")
    if cap:
        box(c, x - 0.085 * s, y + 0.67 * s, x + 0.085 * s, y + 0.79 * s, fill="ink")


def tube(c, x, y, s=1.0, fill=LIQUID, label=True):
    """A closed tube with a label, its tip on (x, y), 0.95 s high."""
    out = [(-0.12, 0.84), (-0.12, 0.3), (-0.05, 0.03), (0, 0), (0.05, 0.03), (0.12, 0.3), (0.12, 0.84)]
    c.polyline([(x + s * u, y + s * v) for u, v in out], closed=True, fill="white", color="ink", width=1.0)
    liq = [(-0.112, 0.36), (-0.112, 0.3), (-0.047, 0.04), (0, 0.012), (0.047, 0.04), (0.112, 0.3), (0.112, 0.36)]
    c.polyline([(x + s * u, y + s * v) for u, v in liq], closed=True, fill=fill, color=fill, width=0.2)
    box(c, x - 0.15 * s, y + 0.84 * s, x + 0.15 * s, y + 0.95 * s, fill="ink")
    if label:
        box(c, x - 0.12 * s, y + 0.45 * s, x + 0.12 * s, y + 0.74 * s, fill=PAPER, width=0.7)
        for v in (0.54, 0.65):
            c.segment((x - 0.08 * s, y + v * s), (x + 0.08 * s, y + v * s), color="muted", width=0.8)


def sheet(c, x, y, s=1.0, ticks=False):
    """A sheet of paper with its middle at (x, y), 0.36 s wide and 0.46 s high."""
    box(c, x - 0.18 * s, y - 0.23 * s, x + 0.18 * s, y + 0.23 * s, fill=PAPER, width=0.9)
    for k, v in enumerate((0.13, 0.03, -0.07)):
        c.segment((x - 0.12 * s, y + v * s), (x + (0.12, 0.08, 0.1)[k] * s, y + v * s), color="muted", width=0.9)
    c.circle((x + 0.08 * s, y - 0.155 * s), 0.04 * s, fill="accent", color="accent", width=0.4)


def shield(c, x, y, s=1.0):
    """A shield with its middle at (x, y), 0.5 s high."""
    out = [(-0.2, 0.22), (0, 0.27), (0.2, 0.22), (0.19, 0.0), (0.12, -0.15), (0, -0.25), (-0.12, -0.15), (-0.19, 0.0)]
    c.polyline([(x + s * u, y + s * v) for u, v in out], closed=True, fill=tint("accent", 0.6), color="ink", width=1.0)
    c.polyline([(x - 0.09 * s, y + 0.01 * s), (x - 0.02 * s, y - 0.07 * s), (x + 0.1 * s, y + 0.1 * s)], color="ink", width=1.4)


def face(c, x, y, r=0.1):
    """A small photograph of a person, with its middle at (x, y)."""
    box(c, x - 1.35 * r, y - 1.6 * r, x + 1.35 * r, y + 1.6 * r, fill=GLASS, width=0.7)
    c.polyline([(x - r, y - 1.55 * r), (x - 0.75 * r, y - 0.7 * r), (x + 0.75 * r, y - 0.7 * r), (x + r, y - 1.55 * r)], closed=True, fill="muted", color="ink", width=0.6)
    c.circle((x, y + 0.35 * r), 0.68 * r, fill="white", color="ink", width=0.7)


def tickmark(c, x, y, s=0.1, color="accent"):
    c.polyline([(x - 0.5 * s, y), (x - 0.1 * s, y - 0.45 * s), (x + 0.65 * s, y + 0.6 * s)], color=color, width=1.5)


def signs(c, x, tops, w=0.8, h=0.72, s=1.0):
    """The three signs of the door: a shield, a number in a frame, a list with ticks and a photograph."""
    for y in tops:
        c.rounded_rect(x, y - h, x + w, y, 0.04 * s, fill=PAPER, color="ink", width=0.9)
    y0, y1, y2 = tops
    shield(c, x + w / 2, y0 - h / 2, s)
    box(c, x + w / 2 - 0.18 * s, y1 - h / 2 - 0.18 * s, x + w / 2 + 0.18 * s, y1 - h / 2 + 0.18 * s, width=1.1)
    c.text((x + w / 2, y1 - h / 2), r"\textbf{1}" if s < 0.8 else r"\large\textbf{1}")
    face(c, x + 0.24 * w, y2 - h / 2, 0.13 * s)
    for v in (0.12, -0.1):
        tickmark(c, x + 0.56 * w, y2 - h / 2 + v * s, 0.12 * s)
        c.segment((x + 0.68 * w, y2 - h / 2 + v * s), (x + 0.92 * w, y2 - h / 2 + v * s), color="muted", width=1.1)


def flask(c, x, y, s=1.0):
    """A flask on (x, y), 0.55 s high."""
    out = [(-0.21, 0), (0.21, 0), (0.05, 0.33), (0.05, 0.52), (-0.05, 0.52), (-0.05, 0.33)]
    c.polyline([(x + s * u, y + s * v) for u, v in out], closed=True, fill="white", color="ink", width=1.0)
    liq = [(-0.195, 0.012), (0.195, 0.012), (0.105, 0.195), (-0.105, 0.195)]
    c.polyline([(x + s * u, y + s * v) for u, v in liq], closed=True, fill="#EFD9A0", color="#EFD9A0", width=0.2)


def rack(c, x, y, s=1.0, k=4):
    """A rack with k tubes on (x, y)."""
    step = 0.13 * s
    for i in range(k):
        u = x + (i - (k - 1) / 2) * step
        c.rounded_rect(u - 0.04 * s, y + 0.05 * s, u + 0.04 * s, y + 0.42 * s, 0.035 * s, fill="white", color="ink", width=0.8)
        c.rounded_rect(u - 0.03 * s, y + 0.06 * s, u + 0.03 * s, y + 0.2 * s, 0.028 * s, fill=LIQUID, color=LIQUID, width=0.2)
    half = (k / 2) * step + 0.04 * s
    box(c, x - half, y + 0.24 * s, x + half, y + 0.29 * s, fill=WOOD, width=0.8)
    box(c, x - half, y, x + half, y + 0.05 * s, fill=WOOD, width=0.8)


def bust(c, x, y, s=1.0, goggles=False, gloves=False):
    """A person from the waist up who looks and reaches to the left; the hand is at (x - 0.62 s, y + 0.2 s)."""
    body = [(-0.2, 0), (-0.2, 0.26), (-0.12, 0.36), (0.12, 0.36), (0.2, 0.26), (0.2, 0)]
    c.polyline([(x + s * u, y + s * v) for u, v in body], closed=True, fill=SHADE, color="ink", width=1.0)
    c.circle((x, y + 0.52 * s), 0.145 * s, fill="white", color="ink", width=1.0)
    c.segment((x - 0.14 * s, y + 0.26 * s), (x - 0.55 * s, y + 0.2 * s), color="ink", width=5.2)
    c.segment((x - 0.14 * s, y + 0.26 * s), (x - 0.55 * s, y + 0.2 * s), color=SHADE, width=3.6)
    c.circle((x - 0.6 * s, y + 0.195 * s), (0.078 if gloves else 0.055) * s, fill=GLOVE if gloves else "white", color="ink", width=1.0)
    if gloves:
        box(c, x - 0.55 * s, y + 0.13 * s, x - 0.44 * s, y + 0.275 * s, fill=GLOVE)
    if goggles:
        c.segment((x - 0.14 * s, y + 0.55 * s), (x + 0.14 * s, y + 0.55 * s), color="ink", width=1.0)
        c.rounded_rect(x - 0.17 * s, y + 0.485 * s, x + 0.03 * s, y + 0.605 * s, 0.03 * s, fill=GLOVE, color="ink", width=1.0)
    else:
        c.circle((x - 0.075 * s, y + 0.55 * s), 0.014 * s, fill="ink", color="ink", width=0.4)


def coat(c, x, y, s=1.0, fill="white"):
    """A coat on a hook; the hook is at (x, y) and the coat hangs 0.5 s down."""
    out = [(-0.05, -0.05), (-0.13, -0.1), (-0.19, -0.32), (-0.13, -0.33), (-0.1, -0.2), (-0.11, -0.5), (0.11, -0.5), (0.1, -0.2),
           (0.13, -0.33), (0.19, -0.32), (0.13, -0.1), (0.05, -0.05)]
    c.polyline([(x + s * u, y + s * v) for u, v in out], closed=True, fill=fill, color="ink", width=0.8)
    c.segment((x, y - 0.06 * s), (x, y - 0.5 * s), color="ink", width=0.6)
    c.circle((x, y - 0.02 * s), 0.028 * s, fill="ink", color="ink", width=0.4)


def bin_(c, x, y, s=1.0):
    """A bin with a lid on (x, y), 0.32 s high."""
    c.polyline([(x - 0.09 * s, y), (x + 0.09 * s, y), (x + 0.12 * s, y + 0.25 * s), (x - 0.12 * s, y + 0.25 * s)], closed=True, fill=SHADE, color="ink", width=0.9)
    box(c, x - 0.14 * s, y + 0.25 * s, x + 0.14 * s, y + 0.295 * s, fill="ink", width=0.5)


def door(c, x, y, w=0.26, h=0.72, fill=WOOD, window=False):
    """A door that stands on y with its left edge at x."""
    box(c, x, y, x + w, y + h, fill=fill)
    c.circle((x + 0.82 * w, y + 0.46 * h), 0.022, fill="ink", color="ink", width=0.4)
    if window:
        box(c, x + 0.2 * w, y + 0.56 * h, x + 0.8 * w, y + 0.88 * h, fill=GLASS, width=0.7)


def person(c, p, h, arm=-60.0, color="ink"):
    """A stick person of height h with the feet at p. arm is the angle in degrees of the front arm; 0 points to the
    right and -60 hangs down. The other hand is at (x - 0.13 h, y + 0.45 h)."""
    x, y = p
    w = 1.0 + 0.45 * h
    hip, neck = (x, y + 0.46 * h), (x, y + 0.8 * h)
    for q in (neck, (x - 0.13 * h, y), (x + 0.13 * h, y)):
        c.path([hip, q], color=color, width=w)
    sh, a = np.array([x, y + 0.73 * h]), math.radians(arm)
    c.path([sh, sh + 0.32 * h * np.array([math.cos(a), math.sin(a)])], color=color, width=w)
    c.path([sh, (x - 0.13 * h, y + 0.45 * h)], color=color, width=w)
    c.circle((x, y + 0.895 * h), 0.1 * h, color=color, width=w, fill="white")

"""Helpers shared by the figures of F6, Chapter 2, "Names and numbers". On a sheet one unit is one inch of the print.
A variable is a box with its name above it and its value inside. What the machine prints stands on a tint."""

import math
import re

from bhb.figlib import tint

CODE = "F6"
PAD = 0.12                 # inches, the two margins of the canvas together
SMALL = "small"            # 9 pt, the least size of a label
SCREEN = tint("ink", 0.9)  # the ground of all that the machine prints
NEW = tint("accent", 0.82)  # the ground of a value that has changed


def w(frac):
    """The print width in inches for a figure block of `width=frac`, a little under the block (F007)."""
    return round(frac * 5.35 - 0.06, 2)


def sheet(c, width, height):
    """Fix the window of a canvas with aspect="equal", so that one unit is one inch."""
    c.view(0, width - PAD, 0, height - PAD)


def words(c, x, y, text, pos="center", color="ink", size=SMALL):
    """One line of words; the strut keeps the lines of both languages at one height."""
    c.text((x, y), "\\strut " + text, pos=pos, color=color, size=size, gap=0)


def code(c, x, y, text, pos="center", color="ink", size=SMALL):
    """Words of the program, in letters of one width. The braces keep the point of a number: a program has no decimal
    comma, in no language."""
    text = re.sub(r"(?<=\d)\.(?=\d)", ".{}", text)
    words(c, x, y, "\\texttt{" + text + "}", pos=pos, color=color, size=size)


def cell(c, x, y, wide, name, value, fill="white", high=0.3, r=0.0, size=SMALL, gap=0.13):
    """A place of the memory: the box with its lower left corner at (x, y), its name above, its value inside."""
    if r:
        c.rounded_rect(x, y, x + wide, y + high, r, color="ink", width=1.0, fill=fill)
    else:
        c.polygon([(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)], color="ink", width=1.0, fill=fill)
    if name:
        code(c, x + wide / 2, y + high + gap, name)
    if value:
        code(c, x + wide / 2, y + high / 2, value, size=size)


def screen(c, x, y, wide, lines, high=0.3):
    """What the machine prints."""
    c.rounded_rect(x, y, x + wide, y + high, 0.05, color=None, fill=SCREEN)
    n = len(lines)
    for i, s in enumerate(lines):
        code(c, x + wide / 2, y + high * (n - i - 0.5) / n, s)


def stop(c, x, y, n, r=0.12):
    """The number of a stop on the map."""
    c.circle((x, y), r, fill="accent", color=None)
    words(c, x, y, "\\textbf{%d}" % n, color="white")


def move(pts, x, y, s=1.0, turn=0.0):
    """The outline pts, made s times as large, turned by `turn` degrees and put at (x, y)."""
    a = math.radians(turn)
    return [(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a)))
            for u, v in pts]


def head(c, x, y, s=1.0):
    """The head and neck of an Adélie penguin that looks to the right: black, a white ring round the eye, a short dark
    bill with feathers over half of it. After the photographs in the field guides: the crown is flat and a little
    peaked at the back. The neck starts at (x, y); the head is about 0.42 s high."""
    skull = [(-0.17, 0.0), (-0.17, 0.12), (-0.18, 0.24), (-0.15, 0.36), (-0.05, 0.43), (0.06, 0.41), (0.14, 0.34),
             (0.18, 0.27), (0.17, 0.2), (0.14, 0.14), (0.14, 0.0)]
    c.spline(move(skull, x, y, s), closed=True, fill="ink", color="ink", width=0.8)
    bill = [(0.15, 0.31), (0.25, 0.27), (0.32, 0.215), (0.31, 0.19), (0.24, 0.205), (0.155, 0.2)]
    c.path(move(bill, x, y, s), closed=True, fill=tint("ink", 0.35), color="ink", width=0.6)
    (ex, ey), = move([(0.055, 0.29)], x, y, s)
    c.circle((ex, ey), 0.045 * s, fill="white", color=None)
    c.circle((ex, ey), 0.024 * s, fill="ink", color=None)


def penguin(c, x, y, s=1.0):
    """An Adélie penguin that stands and looks to the right, with its feet at (x, y). It is about 1.3 s high."""
    back = [(-0.2, 0.06), (-0.29, 0.3), (-0.29, 0.62), (-0.2, 0.86), (-0.15, 0.98), (0.12, 0.98), (0.22, 0.8),
            (0.3, 0.55), (0.3, 0.3), (0.2, 0.06)]
    c.path(move([(-0.2, 0.12), (-0.4, 0.02), (-0.16, 0.04)], x, y, s), closed=True, fill="ink", color="ink", width=0.6)
    c.spline(move(back, x, y, s), closed=True, fill="ink", color="ink", width=0.8)
    belly = [(-0.02, 0.05), (-0.1, 0.3), (-0.08, 0.6), (0.03, 0.86), (0.13, 0.9), (0.215, 0.78), (0.28, 0.55),
             (0.285, 0.3), (0.19, 0.06)]
    c.spline(move(belly, x, y, s), closed=True, fill="white", color=None)
    wing = [(-0.13, 0.8), (-0.06, 0.62), (-0.05, 0.42), (-0.1, 0.24), (-0.17, 0.4), (-0.2, 0.62)]
    c.spline(move(wing, x, y, s), closed=True, fill="ink", color="white", width=0.5)
    for dx in (-0.06, 0.14):
        c.path(move([(dx - 0.07, 0.0), (dx + 0.12, 0.0), (dx + 0.02, 0.09)], x, y, s), closed=True,
               fill=tint("ink", 0.45), color="ink", width=0.5)
    head(c, *move([(0.0, 0.9)], x, y, s)[0], s)


def egg(c, x, y, s=1.0, **kw):
    """An egg that lies on its side, with its middle at (x, y) and 0.3 s long."""
    pts = [(0.15 * math.cos(t) * s + x, 0.11 * math.sin(t) * (1 - 0.18 * math.cos(t)) * s + y)
           for t in (2 * math.pi * i / 40 for i in range(40))]
    c.path(pts, closed=True, **{"fill": "white", "color": "ink", "width": 0.9, **kw})

"""F7, Chapter 15, fig:f7-15-single-file. From a crowd in a tube to one dot in a plot, in four steps."""

import math

from _f7_15 import CELL, CODE, GFP, GLASS, GLOW, axes, card, cell, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
SALT = "#DDEEF8"
W, H = 1.26, 2.62


def stream(c, x, y):
    c.polygon([(x - 0.5, y + 0.72), (x + 0.5, y + 0.72), (x + 0.13, y - 0.12), (x + 0.13, y - 0.72), (x - 0.13, y - 0.72), (x - 0.13, y - 0.12)], fill=SALT, color=GLASS, width=1.0)
    c.polygon([(x - 0.2, y + 0.72), (x + 0.2, y + 0.72), (x + 0.05, y - 0.12), (x + 0.05, y - 0.72), (x - 0.05, y - 0.72), (x - 0.05, y - 0.12)], fill="#F4EBD3", color="muted", width=0.6)
    for u, v, f in ((-0.09, 0.6, GLOW), (0.07, 0.5, CELL), (-0.03, 0.33, CELL), (0.03, 0.12, GLOW), (0, -0.14, CELL), (0, -0.36, GLOW), (0, -0.6, CELL)):
        cell(c, x + u, y + v, 0.05, fill=f, width=0.7)


def beam(c, x, y):
    c.arrow((x - 0.55, y), (x + 0.42, y), color="signal", width=1.6)
    cell(c, x - 0.08, y, 0.14, fill=GLOW)
    c.rounded_rect(x + 0.42, y - 0.15, x + 0.52, y + 0.15, 0.02, fill=tint("muted", 0.6), width=0.8)
    c.rounded_rect(x - 0.24, y + 0.44, x + 0.08, y + 0.54, 0.02, fill=tint("muted", 0.6), width=0.8)
    c.arrow((x + 0.06, y + 0.07), (x + 0.38, y + 0.12), color="signal", width=0.9)
    c.arrow((x + 0.06, y - 0.07), (x + 0.38, y - 0.12), color="signal", width=0.9)
    c.arrow((x - 0.13, y + 0.14), (x - 0.13, y + 0.42), color="signal", width=0.9)
    c.arrow((x - 0.03, y + 0.14), (x - 0.03, y + 0.42), color=GFP, width=1.3)
    say(c, x - 0.08, y + 0.66, "side, colour")
    say(c, x + 0.2, y - 0.3, "forward")
    say(c, x - 0.4, y - 0.15, "beam", color="signal")


def pulses(c, x, y):
    for k, (gap, base) in enumerate(((0.0, 0.2), (0.12, -0.6))):
        c.segment((x - 0.52, y + base), (x + 0.52, y + base), width=0.8)
        f = [(x + u / 100, y + base + 0.4 * max(math.exp(-(((u / 100) - gap) / 0.1) ** 2), math.exp(-(((u / 100) + gap) / 0.1) ** 2))) for u in range(-45, 46)]
        c.path(f, closed=True, fill=tint("signal", 0.7), color="signal", width=1.1)
        if gap:
            for s in (-1, 1):
                cell(c, x + 0.41 + s * 0.047, y + base + 0.36, 0.055, width=0.7)
        else:
            cell(c, x + 0.41, y + base + 0.36, 0.055, width=0.7)


def dot(c, x, y):
    a = axes(c, x - 0.42, y - 0.42, 0.9, 1.05, (0, 1), (0, 1))
    for u, v in ((0.3, 0.2), (0.38, 0.27), (0.45, 0.18), (0.5, 0.3), (0.33, 0.32), (0.6, 0.72), (0.52, 0.8), (0.68, 0.82), (0.58, 0.9)):
        c.point(a(u, v), color="muted", r=1.5)
    p = a(0.66, 0.65)
    c.circle(p, 0.04, fill=GFP, color=None)
    c.path([(p[0], a(0, 0)[1]), p, (a(0, 0)[0], p[1])], color=GFP, width=0.8, dash="dashed")
    say(c, x, y - 0.56, "forward light")
    c.text((x - 0.53, y + 0.1), r"\rotatebox{90}{\strut green}", box=(0.45, 1.2))


STEPS = ((stream, "one behind|the other"), (beam, "light off|the cell"), (pulses, "one cell or|a stuck pair"), (dot, "one event,|one dot"))


@figure(
    "f7-15-single-file",
    size=(5.33, 2.75),
    alt=(
        "Four panels. 1: a wide stream of clean liquid narrows and presses the cells in its middle into single file. 2: a beam "
        "hits one cell; one detector sits forward, one at the side. 3: one cell gives a pulse, a stuck pair gives a pulse of the "
        "same height and about twice the width. 4: the cell is one green dot in a plot of forward light and green light."
    ))
def single_file(c):
    inch(c)
    for k, (draw, words) in enumerate(STEPS):
        x = W / 2 + k * (W + 0.07)
        card(c, x - W / 2, 0, x + W / 2, H)
        c.text((x - W / 2 + 0.13, H - 0.15), r"\textbf{" + str(k + 1) + "}")
        draw(c, x, 1.52)
        lines(c, (x, 0.25), words)

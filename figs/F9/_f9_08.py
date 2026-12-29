"""Helpers shared by the figures of F9, Chapter 8, "Molecules"."""

import math

from bhb.figlib import tint

CODE = "F9"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def words(c, x, y, lines, step=0.5, color="mutedtext", size="footnotesize"):
    """Lines of text, one below the other, centred on (x, y)."""
    y0 = y + step * (len(lines) - 1) / 2
    for k, line in enumerate(lines):
        c.text((x, y0 - k * step), "\\strut " + line, pos="center", size=size, color=color)


def rect(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def box(c, x, y, wd, ht, lines, step=0.5, color="muted", fill="white", ink="ink", width=1.0):
    """A box centred on (x, y) with lines of text in it."""
    c.rounded_rect(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, 0.12, color=color, fill=fill, width=width)
    words(c, x, y, lines, step, color=ink)


def bandage(c, x, y, s=1.0):
    """A rolled bandage seen from its end, with a loose tail."""
    pts = [(x + s * (0.10 + 0.075 * a) * math.cos(a), y + s * (0.10 + 0.075 * a) * math.sin(a))
           for a in [k * math.pi / 14 for k in range(int(14 * 3.5) + 1)]]
    c.circle((x, y), s * 0.95, color="ink", width=1.0, fill="white")
    c.path(pts, color="muted", width=0.9)
    c.path([(x, y - 0.95 * s), (x + 1.45 * s, y - 0.95 * s), (x + 1.45 * s, y - 0.75 * s), (x + 0.58 * s, y - 0.75 * s)],
           color="ink", width=1.0)


def tube(c, x, y, h=1.9, r=0.27, level=0.62, fill="white"):
    """A test tube that stands on y, with liquid up to the share `level` of its height."""
    def outline(top):
        low = [(x + r * math.cos(a), y + r + r * math.sin(a)) for a in [math.pi + k * math.pi / 16 for k in range(17)]]
        return [(x - r, top)] + low + [(x + r, top)]
    c.path(outline(y + h), color="ink", width=1.0, fill="white")
    c.path(outline(y + level * h), color="ink", width=0.6, fill=fill, closed=True)
    c.path(outline(y + h), color="ink", width=1.1)
    c.segment((x - r - 0.08, y + h), (x + r + 0.08, y + h), color="ink", width=1.1)


def thread(c, x, y, h=1.0, a=0.13):
    """A thread that hangs in a tube."""
    c.path([(x + a * math.sin(9 * t / 40), y + h * t / 40) for t in range(41)], color="accent", width=1.4)


LINES = {1: 1.84, 2: 3.05, 3: 4.20, 5: 6.42}      # the first maxima of the Bessel functions J1, J2, J3, J5


def mark(line):
    """The distance of the mark on a layer line from the vertical axis, in steps of the layer lines: u/(2 pi r) times
    the turn, for a radius of 10 and a turn of 34 angstrom."""
    return LINES[line] / (2 * math.pi * 10) * 34


def film(c, x, y, s, arcs=(1, -1), dy=0.0, clip=None):
    """A sign for the film: a square of side s with a cross of dashes and arcs. No copy of the photograph."""
    rect(c, x - s / 2, y - s / 2, x + s / 2, y + s / 2, fill=tint("ink", 0.92), color="ink", width=1.0)
    u = s * 0.40 / 10
    yc = y + dy
    for line in LINES:
        for sy in (1, -1):
            for sx in (1, -1):
                px, py = x + sx * mark(line) * u * 1.25, yc + sy * line * u * 1.25
                c.segment((px - 0.055 * s, py), (px + 0.055 * s, py), color="ink", width=1.6)
    for sy in arcs:
        c.path([(x + 10 * u * math.cos(a), yc + sy * 10 * u * math.sin(a))
                for a in [math.radians(66 + 2 * k) for k in range(25)]], color="ink", width=2.8)


def helix(c, x, y0, turns=1.5, r=0.5, pitch=1.6, front="ink", rungs=True, wide=2.4):
    """A right-handed double helix that stands on y0. The second chain is shifted by three eighths of a turn, so that
    there is a wide and a narrow groove. In front the chains rise from the left to the right."""
    n = int(40 * turns)
    step = turns * pitch / n

    def px(phase, z):
        return x + r * math.cos(2 * math.pi * (z / pitch - phase))

    def near(phase, z):
        return math.sin(2 * math.pi * (z / pitch - phase)) < 1e-9

    def runs(phase, want):
        run, out = [], []
        for k in range(n + 1):
            z = k * step
            if near(phase, z + 1e-6) == want or near(phase, z - 1e-6) == want:
                run.append((px(phase, z), y0 + z))
            elif run:
                out.append(run)
                run = []
        return [q for q in out + [run] if len(q) > 1]

    for phase in (0.0, 0.375):
        for q in runs(phase, False):
            c.path(q, color="muted", width=wide * 0.8)
    if rungs:
        for k in range(int(turns * 10) + 1):
            z = k * pitch / 10
            c.segment((px(0.0, z), y0 + z), (px(0.375, z), y0 + z), color="muted", width=0.8)
    for phase in (0.0, 0.375):
        for q in runs(phase, True):
            c.path(q, color="white", width=wide * 2.0)
            c.path(q, color=front, width=wide)


def letters(c, x, y, row="UUU", side=0.52, color="accent"):
    for k, a in enumerate(row):
        xx = x + (k - (len(row) - 1) / 2) * side
        rect(c, xx - side / 2, y - side / 2, xx + side / 2, y + side / 2, fill="white", color=color, width=1.1)
        c.text((xx, y), a, pos="center", size="footnotesize", color="ink")

"""Helpers shared by the figures of G2, Chapter 10, "Gene control in bacteria". One unit of a drawing is one inch on the page.

The two strands of DNA are two shades of grey-blue. A repressor is one shape in orange: two chains side by side, each with a pocket on its outer side and a foot that
holds the DNA.
RNA polymerase is a rounded body in plum, a message is a teal wave, an inducer is a blue dot. A dashed arrow means closed, a full arrow means read."""

import math

import numpy as np

from bhb.figlib import BACK, FILL, MAIN, MARK, tint
from bhb.figlib.bio import shape as sh

CODE = "G2"
STRAND = (tint("muted", 0.0), tint("muted", 0.45))
REP, REP_FILL = "series2", tint("series2", 0.45)
POL, POL_FILL = "protein", tint("protein", 0.62)
RNA, IND = "series3", "series1"
CRO, CRO_FILL = "plastid", tint("plastid", 0.45)
HAZE = tint("muted", 0.86)
CELL = tint("wall", 0.90)
GAP = 0.055      # between the two strands


def inch(c, w=None, h=None):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    if w:
        c.view(0, w, 0, h)
    return c


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def put(pts, x, y, s=1.0, turn=0.0):
    a = math.radians(turn)
    r = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
    return s * np.asarray(pts, float) @ r.T + np.array([x, y])


# ------------------------------------------------------------------------------------------------ DNA
def dna(c, x0, x1, y, ends=True, width=1.5):
    """Two strands from x0 to x1. The coding strand is the upper one, with its 5' end on the left."""
    for k, dy in enumerate((GAP / 2, -GAP / 2)):
        c.segment((x0, y + dy), (x1, y + dy), color=STRAND[k], width=width, layer=BACK)
    if ends:
        for x, up, low, pos in ((x0 - 0.01, "5'", "3'", "left"), (x1 + 0.01, "3'", "5'", "right")):
            c.label((x, y + 0.075), up, pos=pos, gap=0, math=False, tick=True)
            c.label((x, y - 0.075), low, pos=pos, gap=0, math=False, tick=True)


def gene(c, x0, x1, y, word, fill=None, h=0.20, color="ink", broken=False, italic=True):
    """A gene or a control place as a box on the DNA."""
    c.rounded_rect(x0, y - h / 2, x1, y + h / 2, 0.03, fill=fill or "white", color=color, width=0.8, layer=FILL)
    if word:
        say(c, (x0 + x1) / 2, y + (h / 2 + 0.11 if broken else 0), r"\textit{" + word + "}" if italic else word)
    if broken:
        c.segment((x0 - 0.03, y - h / 2 - 0.04), (x1 + 0.03, y + h / 2 + 0.04), color="series5", width=1.6, layer=MARK)
        c.segment((x0 - 0.03, y + h / 2 + 0.04), (x1 + 0.03, y - h / 2 - 0.04), color="series5", width=1.6, layer=MARK)


def reading(c, x0, x1, y, on):
    """The arrow of the reading: full when the genes are read, dashed when they are closed."""
    c.arrow((x0, y), (x1, y), color="ink" if on else "muted", width=1.9 if on else 1.1, dash="solid" if on else "dashed")


def helix(c, x0, x1, y, r=0.16, pitch=0.62, width=2.6, rungs=True, phase=0.0):
    """A right-handed double helix along the page: a strand in front goes down from left to right."""
    w = 2 * math.pi / pitch
    lag = 2.45
    if rungs:
        for x in np.arange(x0 + pitch / 21, x1, pitch / 10.5):
            a, b = y + r * math.cos(w * (x - x0) + phase), y + r * math.cos(w * (x - x0) + phase + lag)
            c.segment((x, a), (x, b), color=HAZE, width=1.2, layer=BACK)
    n = max(60, int((x1 - x0) / pitch * 40))
    xs = np.linspace(x0, x1, n)
    for front in (False, True):
        for k, f in enumerate((phase, phase + lag)):
            t = w * (xs - x0) + f
            ok = (np.sin(t) > 0) == front
            i = 0
            while i < n:
                if not ok[i]:
                    i += 1
                    continue
                j = i
                while j + 1 < n and ok[j + 1]:
                    j += 1
                a, b = max(0, i - 1), min(n - 1, j + 1)
                pts = [(x, y + r * math.cos(w * (x - x0) + f)) for x in xs[a:b + 1]]
                if len(pts) > 1:
                    if front:
                        c.path(pts, color="white", width=width + 1.6, layer=FILL)
                    c.path(pts, color=STRAND[k], width=width, layer=FILL if front else BACK)
                i = j + 1


# ------------------------------------------------------------------------------------------------ proteins
CHAIN = [(0.012, 0.40), (0.10, 0.435), (0.185, 0.395), (0.212, 0.325), (0.135, 0.268), (0.212, 0.205), (0.175, 0.145), (0.125, 0.115), (0.185, 0.06), (0.155, 0.0), (0.075, 0.0), (0.05, 0.065),
         (0.07, 0.12), (0.012, 0.17)]


def repressor(c, x, y, s=1.0, turn=0.0, full=False, layer=MAIN, fill=None):
    """A pair of repressor chains. (x, y) is the middle between its feet. Each chain has its pocket on the outer side. With an inducer (full) the feet spread."""
    for m in (-1, 1):
        half = [(m * (a + (0.05 if full and b < 0.1 else 0.0)), b + (0.02 if full and b < 0.1 else 0.0)) for a, b in CHAIN]
        c.spline(put(half, x, y, s, turn), closed=True, fill=fill or REP_FILL, color=REP, width=1.0, layer=layer)
        if full:
            c.circle(put([(m * 0.185, 0.268)], x, y, s, turn)[0], 0.045 * s, fill=IND, color=IND, width=0.4, layer=MARK)


def cut_repressor(c, x, y, s=1.0, turn=0.0):
    """The two halves of each chain after the cut: feet and lobes apart."""
    for m in (-1, 1):
        foot = [(m * a, b) for a, b in ((0.04, 0.02), (0.09, -0.03), (0.17, -0.02), (0.19, 0.04), (0.13, 0.09), (0.06, 0.08))]
        lobe = [(m * a, b) for a, b in ((0.05, 0.20), (0.13, 0.17), (0.21, 0.24), (0.22, 0.34), (0.15, 0.42), (0.06, 0.39))]
        for p in (foot, lobe):
            c.spline(put(p, x, y, s, turn), closed=True, fill=REP_FILL, color=REP, width=1.0)


def cro(c, x, y, s=1.0):
    pts = [(0, 0.045), (-0.07, 0.0), (-0.145, 0.03), (-0.15, 0.12), (-0.08, 0.17), (0, 0.13), (0.08, 0.17), (0.15, 0.12), (0.145, 0.03), (0.07, 0.0)]
    c.spline(put(pts, x, y, s), closed=True, fill=CRO_FILL, color=CRO, width=1.1)


def polymerase(c, x, y, s=1.0, flip=False):
    """RNA polymerase round the DNA: a body behind the DNA."""
    m = -1 if flip else 1
    pts = [(-0.30, 0.02), (-0.27, 0.20), (-0.08, 0.27), (0.14, 0.25), (0.31, 0.15), (0.33, 0.04), (0.20, 0.02), (0.20, -0.03), (0.31, -0.06), (0.27, -0.16), (0.08, -0.21), (-0.18, -0.19)]
    c.spline([(x + m * s * a, y + s * b) for a, b in pts], closed=True, fill=POL_FILL, color=POL, width=1.1, layer=BACK)


def wave(c, pts, amp=0.035, waves=7, width=1.7, color=RNA, layer=MAIN):
    """A message as a wave along the line through pts."""
    line = sh.resample(sh.spline(pts), n=waves * 14)
    n = sh.normals(line)
    t = np.linspace(0, waves * 2 * math.pi, len(line))
    c.path(line + n * (amp * np.sin(t))[:, None], color=color, width=width, layer=layer)


def dot(c, x, y, r=0.042, color=IND):
    c.circle((x, y), r, fill=color, color=color, width=0.4, layer=MARK)


def hexagon(c, x, y, r=0.085, fill=None, color="ink", turn=0.0):
    c.path([(x + r * math.cos(math.radians(60 * k + turn)), y + r * math.sin(math.radians(60 * k + turn))) for k in range(6)], closed=True, fill=fill, color=color, width=0.9)


def glucose(c, x, y, r=0.085):
    hexagon(c, x, y, r, fill=tint("energy", 0.55), color="energy")


def lactose(c, x, y, r=0.075):
    """Galactose and glucose, joined."""
    c.segment((x - r, y), (x + r, y), width=1.2)
    hexagon(c, x - 1.35 * r, y, r, fill=tint("series1", 0.55), color="series1")
    hexagon(c, x + 1.35 * r, y, r, fill=tint("energy", 0.55), color="energy")


# ------------------------------------------------------------------------------------------------ graphs
class Plot:
    """Axes in a box of the page, in inches; ylog=True has an axis in doublings."""

    def __init__(self, c, box, xr, yr, ylog=False):
        self.c, self.box, self.xr, self.yr, self.ylog = c, box, xr, yr, ylog

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        t = (x - self.xr[0]) / (self.xr[1] - self.xr[0])
        a, b = self.yr
        s = math.log(y / a) / math.log(b / a) if self.ylog else (y - a) / (b - a)
        return x0 + t * (x1 - x0), y0 + s * (y1 - y0)

    def axes(self, xticks, yticks, xlabel, ylabel, xnames=None, ynames=None, drop=0.38):
        c, (x0, y0, x1, y1) = self.c, self.box
        c.arrow((x0, y0), (x1 + 0.10, y0), width=0.8)
        c.arrow((x0, y0), (x0, y1 + 0.12), width=0.8)
        for k, t in enumerate(xticks):
            x = self(t, self.yr[0])[0]
            c.segment((x, y0), (x, y0 - 0.04), width=0.7)
            c.label((x, y0 - 0.05), xnames[k] if xnames else f"{t:g}", pos="below", tick=True)
        for k, t in enumerate(yticks):
            y = self(self.xr[0], t)[1]
            c.segment((x0, y), (x0 - 0.04, y), width=0.7)
            c.label((x0 - 0.05, y), ynames[k] if ynames else f"{t:g}", pos="left", tick=True)
        say(c, (x0 + x1) / 2, y0 - drop, xlabel)
        say(c, x0 - 0.30, y1 + 0.27, ylabel, pos="right", gap=0)

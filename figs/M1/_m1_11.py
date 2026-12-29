"""Helpers shared by the figures of M1, Chapter 11, "Measuring speed". One unit of a drawing is one inch on the page. An
enzyme is plum with a notch, its substrate is a blue pair of rings, and the products are the two blue rings apart."""

import csv
import math
import os

from bhb.figlib import tint

CODE = "M1"
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DATA = os.path.join(ROOT, "data", "M1", "michaelis-menten-1913", "extract")
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
PLUM = tint("protein", 0.72)
SUB = tint("series1", 0.55)
WET = tint("water", 0.80)


def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def rates(experiment):
    """The rows (sucrose in mmol/L, first rate in degrees per minute) of one experiment of 1913, by rising sucrose."""
    with open(os.path.join(DATA, "rates.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["experiment"] == str(experiment)]
    return sorted((1000 * float(r["sucrose_mol_per_l"]), float(r["rate_deg_per_min"])) for r in rows)


def run(number):
    """The rows (minutes, fall of the reading in degrees) of one time course of 1913."""
    with open(os.path.join(DATA, "progress.csv"), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["run"] == str(number)]
    return [(float(r["time_min"]), float(r["change_deg"])) for r in rows]


def law(s, vmax, km):
    return vmax * s / (km + s)


class Plot:
    """A graph inside a drawing in inches: P(x, y) gives the place of a data point."""

    def __init__(self, c, box, xr, yr):
        self.c, self.box, self.xr, self.yr = c, box, xr, yr

    def __call__(self, x, y):
        (a, b, d, e), (x0, x1), (y0, y1) = self.box, self.xr, self.yr
        return (a + (d - a) * (x - x0) / (x1 - x0), b + (e - b) * (y - y0) / (y1 - y0))

    def frame(self, xticks, yticks, over=0.12):
        c, (a, b, d, e) = self.c, self.box
        c.arrow((a, b), (d + over, b), width=0.8)
        c.arrow((a, b), (a, e + over), width=0.8)
        for x, words in xticks:
            p = self(x, self.yr[0])
            c.segment(p, (p[0], p[1] - 0.05), width=0.8)
            say(c, p[0], p[1] - 0.17, words)
        for y, words in yticks:
            p = self(self.xr[0], y)
            c.segment(p, (p[0] - 0.05, p[1]), width=0.8)
            say(c, p[0] - 0.05, p[1], words, pos="left", gap=1.5)

    def curve(self, fn, x0, x1, n=160, power=2.0, **kw):
        """A curve with more points at its left end, where it bends most."""
        kw.setdefault("width", 1.6)
        xs = [x0 + (x1 - x0) * (k / n) ** power for k in range(n + 1)]
        self.c.path([self(x, fn(x)) for x in xs], **kw)


def dot(c, p, r=0.045, fill="series1", color="white"):
    c.circle(p, r, fill=fill, color=color, width=0.5)


def square(c, p, r=0.045, color="series2", fill="white"):
    x, y = p
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=fill, color=color, width=1.2)


def triangle(c, p, r=0.058, color="series3", fill="white"):
    x, y = p
    c.polygon([(x - r, y - 0.6 * r), (x + r, y - 0.6 * r), (x, y + r)], fill=fill, color=color, width=1.2)


def bar(c, x, y0, y1, cap=0.035, color="ink", width=1.0):
    c.path([(x, y0), (x, y1)], color=color, width=width)
    for y in (y0, y1):
        c.path([(x - cap, y), (x + cap, y)], color=color, width=width)


def ngon(c, x, y, r, n, start=90.0, fill=SUB, color="series1", width=1.1):
    c.polygon([(x + r * math.cos(math.radians(start + 360 * k / n)), y + r * math.sin(math.radians(start + 360 * k / n))) for k in range(n)], fill=fill, color=color, width=width)


def six(c, x, y, s=1.0):
    """The glucose half: a ring of six."""
    ngon(c, x, y, 0.105 * s, 6, 0)


def five(c, x, y, s=1.0):
    """The fructose half: a ring of five."""
    ngon(c, x, y, 0.10 * s, 5, 90)


def sucrose(c, x, y, s=1.0):
    """The two rings with their tie, centred on (x, y)."""
    c.path([(x - 0.06 * s, y), (x + 0.06 * s, y)], color="series1", width=2.0)
    six(c, x - 0.13 * s, y, s)
    five(c, x + 0.13 * s, y, s)


def enzyme(c, x, y, r=0.42, slot=0.27, deep=0.20, fill=PLUM, color="protein", width=1.3):
    """A round enzyme with a notch at the top; (x, y) is its centre. `slot` is half the width of the notch and `deep` its depth."""
    a0 = math.degrees(math.asin(slot / r))
    pts = [(x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t))) for t in [90 + a0 + (360 - 2 * a0) * k / 60 for k in range(61)]]
    top = y + math.sqrt(r * r - slot * slot)
    q = min(0.5 * slot, 0.5 * deep)
    floor = [(x + slot, top - deep + q), (x + slot - 0.3 * q, top - deep + 0.3 * q), (x + slot - q, top - deep), (x - slot + q, top - deep), (x - slot + 0.3 * q, top - deep + 0.3 * q), (x - slot, top - deep + q)]
    c.polygon(pts + floor, fill=fill, color=color, width=width)
    return top - deep            # the height of the floor of the notch


def tiny(c, x, y, busy, r=0.095):
    """One small enzyme of a crowd: a disc with a notch, and a blue dot in it when it is busy."""
    enzyme(c, x, y, r, 0.055, 0.075, width=0.9)
    if busy:
        c.circle((x, y + 0.055), 0.045, fill="series1", color="series1")

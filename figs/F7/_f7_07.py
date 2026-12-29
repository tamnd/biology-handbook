"""Helpers of the figures of F7, Chapter 7, "Gels". One unit of a drawing is one inch on the page.

A gel of DNA is dark with pale bands, a gel of protein is pale with dark bands. No band is placed by hand: way(pairs)
and fall(mass) give the distance, and the run adds a small error."""

import math

import numpy as np
from bhb.figlib import BACK, Canvas, tint  # noqa: F401

CODE = "F7"
PALE = tint("muted", 0.88)
SHADE = tint("muted", 0.62)
DARK = "#2B3442"
GLOW = "#F3EFD9"
LADDER = (10000, 5000, 3000, 2000, 1500, 1000, 500)


def way(pairs):
    """The distance in mm of straight DNA on the made-up gel. One over the distance follows the curve of Van Winkle,
    Beheshti and Rill (2002): 1/d = b + a (1 - exp(-L/g))."""
    return 1 / (1 / 72 + (1 - math.exp(-pairs / 9000)) / 11)


def fall(mass):
    """The distance in mm of a coated chain of this mass (in thousands) on a made-up gel with SDS."""
    return 60 - 46 * math.log10(mass / 10)


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law"."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def say(c, x, y, words, pos="center", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    c.text((x, y), r"\strut " + words, pos=pos, **kw)


def rows(c, x, y, words, step=0.165, pos="center", **kw):
    """Words on several lines, each on its own line of fixed height; y is the lowest line."""
    parts = words.split("|")
    for k, w in enumerate(parts):
        say(c, x, y + step * (len(parts) - 1 - k), w, pos=pos, gap=0, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def mix(k, a=GLOW, b=DARK):
    """A colour between b (k = 0) and a (k = 1)."""
    p, q = ([int(s[i : i + 2], 16) for i in (1, 3, 5)] for s in (a, b))
    return "#" + "".join(f"{round(v + k * (u - v)):02X}" for u, v in zip(p, q, strict=True))


def glow(c, x, y, s=1.0, wide=0.4, high=0.075):
    """A band of DNA on a dark gel, with the brightness s from 0 to 1."""
    if s < 0.03:
        return
    for k, w, h in ((0.25, 1.0, 1.7), (0.55, 0.97, 1.15), (1.0, 0.9, 0.6)):
        r = h * high / 2
        c.rounded_rect(x - w * wide / 2, y - r, x + w * wide / 2, y + r, 0.9 * r, fill=mix(k * s), color=None)


def stain(c, x, y, s=1.0, wide=0.4, high=0.085, color="ink"):
    """A band of protein on a pale gel, with the strength s from 0 to 1."""
    h = high * (0.45 + 0.55 * s)
    c.rounded_rect(x - wide / 2, y - h / 2, x + wide / 2, y + h / 2, 0.45 * h, fill=tint(color, 0.55 * (1 - s) + 0.35), color=None)
    c.rounded_rect(x - 0.45 * wide, y - 0.32 * h, x + 0.45 * wide, y + 0.32 * h, 0.3 * h, fill=tint(color, 0.6 * (1 - s)) if s < 1 else color, color=None)


def slab(c, x0, x1, top, low, dark=True):
    c.rounded_rect(x0, low, x1, top, 0.04, fill=DARK if dark else PALE, color="ink", width=0.9)


def well(c, x, top, wide=0.4, dark=True):
    c.rounded_rect(x - wide / 2, top - 0.13, x + wide / 2, top - 0.06, 0.01, fill=mix(0.0, b="#11161E") if dark else tint("muted", 0.4), color=None)


def minus(c, x, y, r=0.045, color="ink"):
    c.circle((x, y), r, fill="white", color=color, width=0.6)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=color, width=0.8)


def ends(c, x, top, low, color="ink"):
    """The signs of the two poles beside a gel."""
    for y, plus in ((top, False), (low, True)):
        c.circle((x, y), 0.085, fill="white", color=color, width=0.8)
        c.segment((x - 0.045, y), (x + 0.045, y), color=color, width=1.0)
        if plus:
            c.segment((x, y - 0.045), (x, y + 0.045), color=color, width=1.0)


def blob(c, x, y, r, fill, color="ink", seed=0, bump=0.12, width=0.8):
    """A folded protein as a lumpy round shape."""
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 6.28, 3)
    t = np.linspace(0, 2 * math.pi, 28, endpoint=False)
    rr = r * (1 + bump * (0.6 * np.sin(2 * t + ph[0]) + 0.5 * np.sin(3 * t + ph[1]) + 0.3 * np.sin(5 * t + ph[2])))
    c.spline(np.stack([x + rr * np.cos(t), y + rr * np.sin(t)], axis=1), closed=True, fill=fill, color=color, width=width)


def wave(x, y, long, high=0.035, step=0.16, turn=0.0, n=9):
    """The points of a wavy thread from (x, y), of this length, in the direction `turn` (degrees)."""
    k = max(3, round(long / step * n))
    s = np.linspace(0, long, k)
    u = high * np.sin(2 * math.pi * s / step)
    a = math.radians(turn)
    return np.stack([x + s * math.cos(a) - u * math.sin(a), y + s * math.sin(a) + u * math.cos(a)], axis=1)


def coated(c, x, y, long, width=1.5, color="series1", gap=0.1, turn=0.0, coat=True):
    """An unfolded chain with its coat of SDS: short tails on both sides, each with a charged head."""
    a = math.radians(turn)
    t, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    p = np.array([x, y])
    if coat:
        for k in range(max(2, round(long / gap))):
            q = p + t * (gap * (k + 0.5) * long / (gap * max(2, round(long / gap))))
            for s in (1, -1):
                c.segment(q, q + s * 0.075 * n, color="muted", width=0.7)
                c.circle(q + s * 0.09 * n, 0.018, fill="series2", color=None)
    c.segment(p, p + long * t, color=color, width=width)


def strains(c, x0, top, low, seen, wide=0.62, seed=3, band=0.44, mm=64):
    """The gel of the strain test. `seen` has for each lane a list of (pairs, brightness); the first lane is the ladder.
    Gives back the function from mm to the height on the page."""
    rng = np.random.default_rng(seed)
    x1 = x0 + wide * len(seen)
    slab(c, x0, x1, top, low)

    def y(d):
        return top - 0.1 - (top - low - 0.1) * d / mm

    mid = (len(seen) - 1) / 2
    for k, bands in enumerate(seen):
        x = x0 + wide * (k + 0.5)
        well(c, x, top, band)
        smile = 1 - 0.012 * ((k - mid) / mid) ** 2
        for pairs, s in bands:
            glow(c, x, y(way(pairs) * smile + rng.normal(0, 0.12)), s, band)
    return y


RULER = [(10000, 0.75), (5000, 0.7), (3000, 1.0), (2000, 0.65), (1500, 0.6), (1000, 0.55), (500, 0.42)]

"""F9, Chapter 5, fig:f9-05-chapter-map. The six stops of the chapter."""

import math

from _f9_05 import CODE, GREYS, PALE, SOFT, box, falcon, finch_head, flat, number, rabbit, smooth, upright, w  # noqa: F401
from bhb.figlib import figure

R = 1.3


def teacher(c, x, y):
    c.polygon([(x - 0.6, y - 1.02), (x + 0.6, y - 1.02), (x + 0.6, y - 0.62), (x - 0.6, y - 0.62)], fill=SOFT,
              color="ink", width=0.8)
    falcon(c, x - 0.02, y - 0.62, 0.78, detail=False)


def old_earth(c, x, y):
    top = [(x - 1.1, y - 0.02), (x - 0.6, y + 0.12), (x - 0.1, y - 0.08), (x + 0.5, y + 0.1), (x + 1.1, y - 0.05)]
    upright(c, x - 1.0, x + 1.0, y - 0.82, top, thick=0.3)
    h = [0, y + 0.42, y + 0.78]
    base = [(x - 1.0, smooth(top, x - 1.0)), *top[1:-1], (x + 1.0, smooth(top, x + 1.0))]
    flat(c, x - 1.0, x + 1.0, h, [PALE, "white"], base=base)


def two_beaks(c, x, y):
    finch_head(c, x - 0.12, y + 0.5, 0.62, deep=True)
    finch_head(c, x - 0.12, y - 0.55, 0.62, deep=False)


def envelope(c, x, y):
    c.polygon([(x - 0.95, y - 0.6), (x + 0.95, y - 0.6), (x + 0.95, y + 0.6), (x - 0.95, y + 0.6)], fill="white",
              color="ink", width=1.0)
    c.path([(x - 0.95, y - 0.6), (x - 0.2, y + 0.08)], color="ink", width=0.7)
    c.path([(x + 0.95, y - 0.6), (x + 0.2, y + 0.08)], color="ink", width=0.7)
    c.path([(x - 0.95, y + 0.6), (x, y - 0.12), (x + 0.95, y + 0.6)], color="ink", width=1.0)
    c.circle((x, y - 0.08), 0.17, color="accent", fill="accent", width=0.8)


def gap(c, x, y):
    rabbit(c, x - 0.6, y + 0.12, 0.42, fill=SOFT)
    rabbit(c, x + 0.6, y + 0.12, 0.42, flip=-1)
    c.path([(x - 0.6, y + 0.02), (x - 0.6, y - 0.18), (x + 0.6, y - 0.18), (x + 0.6, y + 0.02)], color="ink", width=0.8)
    c.segment((x, y - 0.18), (x, y - 0.4), color="ink", width=0.8)
    c.text((x, y - 0.75), "?", pos="center", size="large", color="accent")


def critics(c, x, y):
    gx, gy, r = x - 0.12, y + 0.14, 0.78
    c.circle((gx, gy), r, color="ink", fill="white", width=1.0)
    for f in (0.42, 0.8):
        c.path([(gx + f * r * math.cos(t), gy + r * math.sin(t))
                for t in (2 * math.pi * k / 60 for k in range(61))], color="muted", width=0.6)
    for h in (-0.5, 0.0, 0.5):
        q = r * math.sqrt(1 - h * h)
        c.segment((gx - q, gy + h * r), (gx + q, gy + h * r), color="muted", width=0.6)
    kx, ky, k = x + 0.48, y - 0.46, 0.46
    c.circle((kx, ky), k, color="ink", fill="white", width=1.0)
    for i in range(12):
        a = math.radians(30 * i)
        c.segment((kx + 0.8 * k * math.cos(a), ky + 0.8 * k * math.sin(a)),
                  (kx + 0.93 * k * math.cos(a), ky + 0.93 * k * math.sin(a)), color="ink", width=0.6)
    c.segment((kx, ky), (kx, ky + 0.3), color="accent", width=1.1)
    c.segment((kx, ky), (kx - 0.2, ky + 0.12), color="accent", width=1.1)


STOPS = [("A teacher", teacher, 2.6, 6.75), ("An old Earth", old_earth, 7.93, 6.75),
         ("The finches", two_beaks, 13.27, 6.75), ("A letter", envelope, 13.27, 2.3), ("A gap", gap, 7.93, 2.3),
         ("The critics", critics, 2.6, 2.3)]


@figure("f9-05-chapter-map", size=(w(1), 3.0), aspect="equal",
        alt="A path with six numbered stops, each with a small picture. One, a teacher: a bird on a block. Two, an old"
            " Earth: upright layers under flat layers. Three, the finches: two beaks. Four, a letter: an envelope. Five,"
            " a gap: two parents and a question mark. Six, the critics: a globe with a clock.")
def chapter_map(c):
    c.view(0, 15.87, 0.2, 9.2)
    for (_, _, x0, y0), (_, _, x1, y1) in zip(STOPS, STOPS[1:]):
        if y0 == y1:
            s = 1 if x1 > x0 else -1
            c.path([(x0 + s * (R + 0.15), y0), (x1 - s * (R + 0.2), y1)], color="muted", width=1.2, arrow="->")
        else:
            c.spline([(x0 + R + 0.1, y0 - 0.1), (x0 + 2.3, y0 - 1.0), (x0 + 2.3, y1 + 1.0), (x0 + R + 0.2, y1 + 0.1)],
                     color="muted", width=1.2, arrow="->")
    for n, (name, draw, x, y) in enumerate(STOPS, 1):
        c.circle((x, y), R, color="muted", fill="white", width=1.0)
        draw(c, x, y)
        number(c, x - 1.12, y + 1.0, n)
        c.text((x, y - R - 0.42), "\\strut " + name, pos="center", size="footnotesize", color="ink")

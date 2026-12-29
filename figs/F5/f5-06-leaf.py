"""F5, Chapter 6, fig:f5-06-leaf. Rubisco in its chloroplast, and the share of its sites that hold a sugar against the
total sugar for each site. The sites are 4 mmol/L and the Michaelis constant is 0.02 mmol/L."""

import math

from _f5_06 import CODE, Plot, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Left: a leaf cell with green chloroplasts, one enlarged with many round sites, nearly each with a dot in it. "
       "Right: share of sites filled against total RuBP for each site, 0 to 5. A solid line rises straight, turns "
       "near 1 and goes flat. A dashed line is near 1 from the start. Marks: below 2, slower; 4 to 5, normal plants.")
SITES, KM = 4.0, 0.02


def filled(per_site):
    """The share of full sites when the bound sugar is counted (the smaller root of a quadratic equation)."""
    s = per_site * SITES
    b = SITES + s + KM
    return (b - math.sqrt(b * b - 4 * SITES * s)) / 2 / SITES


def simple(per_site):
    s = per_site * SITES
    return s / (KM + s)


def grain(c, x, y, a, b, turn):
    t0 = math.radians(turn)
    pts = [(x + a * math.cos(t) * math.cos(t0) - b * math.sin(t) * math.sin(t0),
            y + a * math.cos(t) * math.sin(t0) + b * math.sin(t) * math.cos(t0)) for t in
           (2 * math.pi * i / 30 for i in range(30))]
    c.path(pts, closed=True, color="plastid", width=0.8, fill=tint("plastid", 0.6))


@figure("f5-06-leaf", size=(w(1), 2.75), panels=2, ratios=(1, 1.45), alt=ALT)
def in_leaf(a, b):
    a.view(0, 2.05, 0, 2.42)
    a.rounded_rect(0.05, 0.12, 0.88, 2.34, 0.16, width=1.5, color="wall", fill=tint("wall", 0.88))
    a.rounded_rect(0.24, 0.36, 0.69, 2.1, 0.14, width=0.7, color="water", fill=tint("water", 0.88))
    for x, y, turn in ((0.15, 0.5, 90), (0.15, 0.95, 90), (0.15, 1.4, 90), (0.15, 1.85, 90), (0.79, 0.55, 90),
                       (0.79, 1.0, 90), (0.79, 1.9, 90), (0.46, 0.24, 0), (0.46, 2.22, 0)):
        grain(a, x, y, 0.16, 0.065, turn)
    grain(a, 0.79, 1.45, 0.16, 0.065, 90)
    cx, cy, r = 1.47, 1.23, 0.56
    for s in (1, -1):
        a.segment((0.8, 1.45 + s * 0.13), (cx - 0.16, cy + s * (r - 0.03)), color="muted", width=0.5)
    a.circle((cx, cy), r, width=1.0, color="plastid", fill=tint("plastid", 0.86))
    k = 0
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, y = cx + 0.19 * i + 0.095 * (j % 2), cy + 0.165 * j
            if math.hypot(x - cx, y - cy) > r - 0.1:
                continue
            k += 1
            a.circle((x, y), 0.062, width=0.8, fill="white")
            if k not in (9, 21):
                a.point((x, y), color="accent", r=1.9)
    a.text((cx, 0.4), "\\strut sites with RuBP")
    a.text((cx, 2.05), "\\strut chloroplast")
    a.caption = "full of one enzyme"

    b.view(0, 3.0, 0, 2.42)
    p = Plot(b, (0.36, 2.78, 0.47, 2.0), (0, 5), (0, 1.1))
    for lo, hi, words in ((0, 2, "slower"), (4, 5, "normal")):
        b.path([p.at(lo, 0), p.at(hi, 0), p.at(hi, 0.24), p.at(lo, 0.24)], color=None, closed=True,
               fill=tint("ink", 0.86 if lo else 0.93))
        b.text(p.at((lo + hi) / 2 + (0.45 if lo == 0 else 0), 0.12), "\\strut " + words)
    p.frame((0, 1, 2, 3, 4, 5), (0, 0.5, 1), "RuBP for each site, free and bound", "share of sites that are full")
    p.draw(simple, 0, 5, n=1500, width=1.0, dash="dashed")
    p.draw(filled, 0, 5, n=1000, color="accent", width=1.7)
    assert abs(filled(1) - 0.93) < 0.003 and abs(filled((KM + SITES / 2) / SITES) - 0.5) < 1e-9 and simple(0.05) > 0.9
    b.text(p.at(1.35, 0.68), "\\strut bound RuBP counted", pos="right", gap=0, color="accent")
    b.segment(p.at(1.3, 0.68), p.at(0.72, 0.68), color="muted", width=0.5)
    b.text(p.at(1.35, 0.44), "\\strut simple formula", pos="right", gap=0)
    b.segment(p.at(1.3, 0.44), p.at(0.03, 0.62), color="muted", width=0.5)
    b.caption = "where the sites fill up"

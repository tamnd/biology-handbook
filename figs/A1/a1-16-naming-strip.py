"""A1, Chapter 16, fig:a1-16-naming-strip (01-a-moth-with-no-name.md). The five steps from a catch to a name. The years in
the last panel are made up. Our own drawing."""

import numpy as np

from _a1_16 import BROWN, CODE, GREEN, Pen, moth, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 5           # one panel for each step of mech:a1-16-naming


@figure("a1-16-naming-strip", size=(w(1), 1.75), panels=5,
        alt="Five panels in a row. Panel 1, compare: a small moth beside a drawer with three other moths. Panel 2, choose a"
            " type: one moth on a pin with a label. Panel 3, describe: a sheet with lines of text and a drawing of a wing."
            " Panel 4, publish: an open journal with a name in italics. Panel 5, an older name?: two labels with the years"
            " 1771 and 1758, the older one circled.")
def naming_strip(p1, p2, p3, p4, p5):
    for p in (p1, p2, p3, p4, p5):
        p.view(0, 1, 0, 1.25)
    p1.rounded_rect(0.12, 0.08, 0.88, 0.72, 0.03, color="ink", width=1.0, fill=tint(BROWN, 0.8))
    for k, col in enumerate((GREEN, "ink", "signal")):
        moth(p1, 0.27 + 0.23 * k, 0.38, 0.36, angle=90, colour=col, light=0.55)
    moth(p1, 0.5, 1.0, 0.46)
    p1.caption = "compare"
    moth(p2, 0.5, 0.82, 0.62)
    p2.segment((0.52, 1.18), (0.52, 0.1), color="ink", width=1.0)
    p2.point((0.52, 1.18), r=1.8, color="ink")
    p2.rounded_rect(0.2, 0.28, 0.84, 0.52, 0.02, color="ink", width=0.8, fill="white")
    p2.text((0.52, 0.4), "\\strut type", color="accent")
    p2.caption = "choose a type"
    p3.polygon([(0.16, 0.08), (0.84, 0.08), (0.84, 1.18), (0.16, 1.18)], fill="white", color="ink", width=0.9)
    for k in range(5):
        p3.segment((0.25, 1.06 - 0.09 * k), (0.75 if k < 4 else 0.55, 1.06 - 0.09 * k), color="muted", width=1.0)
    q = Pen(p3, 0.5, 0.33, 0.55)
    q.blob([(-0.48, 0.0), (-0.1, 0.16), (0.4, 0.14), (0.48, 0.0), (0.2, -0.13), (-0.2, -0.08)], fill=tint(BROWN, 0.6), width=0.8)
    for b in (0.1, 0.02, -0.06):
        q.line([(-0.44, 0.0), (0.36, b)], width=0.5)
    q.disc(0.12, 0.06, 0.04)
    p3.caption = "describe"
    for m in (-1, 1):
        t = np.linspace(0, 1, 12)
        top = [(0.5 + m * 0.44 * u, 0.98 + 0.08 * np.sin(np.pi * u)) for u in t]
        p4.polygon(top + [(a, b - 0.72) for a, b in reversed(top)], fill="white", color="ink", width=0.9)
    p4.text((0.27, 0.72), "\\textit{A. b.}", color="accent")
    for k in range(4):
        p4.segment((0.58, 0.88 - 0.12 * k), (0.88, 0.88 - 0.12 * k), color="muted", width=1.0)
    for k in range(2):
        p4.segment((0.12, 0.54 - 0.12 * k), (0.42, 0.54 - 0.12 * k), color="muted", width=1.0)
    p4.caption = "publish"
    for y, year in ((0.9, "1771"), (0.36, "1758")):
        p5.rounded_rect(0.24, y - 0.13, 0.76, y + 0.13, 0.03, color="ink", width=0.8, fill="white")
        p5.text((0.5, y), "\\strut " + year)
    t = np.linspace(0, 2 * np.pi, 40)
    p5.path(np.stack([0.5 + 0.42 * np.cos(t), 0.36 + 0.26 * np.sin(t)], axis=1), color="accent", width=1.6)
    p5.caption = "older name?"

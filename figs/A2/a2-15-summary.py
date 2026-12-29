"""A2, Chapter 15, fig:a2-15-summary. The chapter in three pictures."""

import numpy as np

from _a2_15 import FAINT, ROSE, SHADE, UTERUS, alveolus, closed, drop, foetus, line, lungs, oval, ovary, put, say, sperm, testis, w
from bhb.figlib import figure

W, H = w(1), 3.00
TWIG = "#F6E3C8"


@figure("a2-15-summary", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three panels. Two givers: a testis with many small sperm and the words 64 days, and an ovary with one egg and the words 12 to 50 years. Two in one body: a uterus with a small foetus, its cord "
            "and a placenta, and the words plasma plus 48 percent, heart plus 31 percent. Outside: two lungs that are open with an arrow of air, and an alveolus with a drop of milk.")
def summary(a, b, d):
    for c in (a, b, d):
        c.view(0, 1.72, 0, 2.62)
        c.rounded_rect(0.02, 0.02, 1.70, 2.60, 0.08, fill=FAINT, color=None)
    a.caption, b.caption, d.caption = "two givers", "two in one body", "outside"
    testis(a, 0.40, 2.00, 0.88)
    for x, y in ((0.90, 2.34), (1.02, 2.21), (0.88, 2.08), (1.04, 1.95), (0.90, 1.82), (1.02, 1.69)):
        sperm(a, x + 0.46, y, 0.42, 0)
    say(a, 0.86, 1.44, "64 days")
    ovary(a, 0.50, 0.80, 0.36, 0.25, ripe=True)
    a.arrow((0.86, 0.83), (1.10, 0.83), color="accent", width=1.4)
    a.circle((1.32, 0.83), 0.15, fill="white", color="ink", width=0.7)
    a.circle((1.32, 0.83), 0.12, fill=SHADE, color="ink", width=1.0)
    say(a, 0.86, 0.26, "12 to 50 years")

    f = put(0.86, 1.62, 1.0)
    outer = closed([(0.0, 0.88), (0.44, 0.80), (0.72, 0.42), (0.70, -0.10), (0.44, -0.54), (0.16, -0.74), (0.13, -0.88), (-0.13, -0.88), (-0.16, -0.74), (-0.44, -0.54), (-0.70, -0.10), (-0.72, 0.42), (-0.44, 0.80)])
    b.polygon(f(outer), fill=ROSE, color="ink", width=1.1)
    b.polygon(f(closed([(0.0, 0.76), (0.37, 0.69), (0.60, 0.36), (0.58, -0.08), (0.34, -0.44), (0.0, -0.60), (-0.34, -0.44), (-0.58, -0.08), (-0.60, 0.36), (-0.37, 0.69)])), fill="white", color="ink", width=0.8)
    b.polygon(f(closed([(-0.44, 0.58), (-0.16, 0.73), (0.16, 0.73), (0.44, 0.58), (0.24, 0.54), (0.0, 0.52), (-0.24, 0.54)])), fill="accent", color="ink", width=0.8)
    line(b, *f([(0.02, 0.54), (-0.22, 0.42), (-0.42, 0.18), (-0.38, -0.10), (-0.12, -0.12)]), color="ink", width=4.2)
    line(b, *f([(0.02, 0.54), (-0.22, 0.42), (-0.42, 0.18), (-0.38, -0.10), (-0.12, -0.12)]), color=TWIG, width=2.6)
    foetus(b, 0.89, 1.52, 0.92, angle=0)
    say(b, 0.86, 0.42, r"plasma +48\,\%")
    say(b, 0.86, 0.22, r"heart +31\,\%")

    lungs(d, 0.86, 1.86, 1.12)
    d.arrow((0.86, 2.56), (0.86, 2.12), color="accent", width=1.6)
    alveolus(d, 0.56, 0.72, 0.36)
    drop(d, 1.24, 0.72, 0.52)
    say(d, 0.44, 2.42, "air")
    say(d, 0.86, 0.20, "milk")

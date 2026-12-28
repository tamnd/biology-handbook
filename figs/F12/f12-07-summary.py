"""F12, Chapter 7, fig:f12-07-summary (summary.md). Look for the mark, follow the guest home, take the smallest step that helps."""

import numpy as np

from _f12_07 import LIGHT, PALE, RED, box, glass, hoverfly, larva, mosquito, pail, pupa, put, say, w, wasp
from bhb.figlib import figure

W, H = 1.62, 2.30


def frame(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.01, 0.01, W - 0.01, H - 0.01, 0.06, color="muted", width=0.6, fill="white")


@figure("f12-07-summary", size=(w(1), 2.75), panels=3, cols=3, aspect="equal",
        alt="Three panels. a, look: a wasp with a thin waist above a hoverfly with one pair of wings and large eyes, the marks in colour. b, follow: "
            "a bucket with a larva, a pupa and a mosquito, joined by arrows, and the words 7 to 9 days. c, act: a bucket turned upside down, a "
            "window with a screen and a glass with a lid.")
def summary(a, b, d):
    for c in (a, b, d):
        frame(c)
    wasp(a, put(0.84, 1.62, 1.14), 1.0, mark=True)
    hoverfly(a, put(0.81, 0.62, 1.02), 1.0, mark=True)
    a.caption = "look"
    s = pail(b, 0.81, 0.14, 1.36, 1.50, water=0.70, cut=True)
    larva(b, 0.34, s, 0.74, 1, color=LIGHT)
    pupa(b, 0.86, s, 0.58, 1, color=LIGHT)
    mosquito(b, put(0.86, s + 0.52, 0.62), 0.9, mark=False)
    b.arrow((0.56, s - 0.12), (0.74, s - 0.12), color="accent", width=1.6)
    b.arrow((1.00, s + 0.04), (1.00, s + 0.26), color="accent", width=1.6)
    say(b, 0.81, 0.32, "7 to 9 days", color="accent")
    b.caption = "follow"
    # act: a screen, a bucket upside down, a glass with a lid
    box(d, 0.30, 1.20, 1.32, 2.14, fill="white", width=2.0)
    for u in np.arange(0.40, 1.30, 0.092):
        d.path([(u, 1.20), (u, 2.14)], color="muted", width=0.45)
    for v in np.arange(1.29, 2.12, 0.092):
        d.path([(0.30, v), (1.32, v)], color="muted", width=0.45)
    box(d, 0.22, 1.10, 1.40, 1.20, fill=PALE, width=1.0)
    d.polygon([(0.12, 0.14), (0.22, 0.72), (0.76, 0.72), (0.86, 0.14)], fill=LIGHT, color="ink", width=1.1)
    d.path([(0.10, 0.14), (0.88, 0.14)], color="ink", width=2.4)
    glass(d, 1.22, 0.14, 0.44, 0.58, lid=True)
    d.caption = "act"

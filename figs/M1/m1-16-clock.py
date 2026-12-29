"""M1, Chapter 16, fig:m1-16-clock (section 4). Changes in the alpha chain against time, from data/M1/globins/extract/times.csv."""

import math

from _m1_16 import GLOBINS, Plot, inch, rows, say, w
from bhb.figlib import figure

W, H = w(1), 3.35
WHERE = {"mouse": (-10, 0.035, "left"), "cattle": None, "horse": (12, -0.045, "right"), "dog": (10, 0.045, "right"), "chicken": (10, -0.03, "right"),
         "clawed frog": (-8, 0.045, "left"), "carp": (-6, 0.05, "left"), "spiny dogfish": (17, -0.095, "center")}


@figure("m1-16-clock", size=(W, H), aspect="equal",
        alt="A plot. The horizontal axis is the time since the last common ancestor in million years, from 0 to 600. The vertical axis is the number of changes for each place, "
            "from 0 to 1. Eight dots stand for the alpha chain of mouse, cattle, horse, dog, chicken, clawed frog, carp and spiny dogfish against the human chain. They rise from "
            "0.13 at about 90 million years to 0.7 at 435 million years. A straight line from the origin runs through the cloud. A dashed line at 0.81, the value for human alpha "
            "and beta, meets it near 540 million years.")
def clock(c):
    inch(c, W, H)
    f = Plot(c, (0.46, 0.58, 5.02, 2.90), (0, 600), (0, 1))
    pts = [(r["species"], float(r["million_years"]), -math.log(1 - int(r["alpha_differ"]) / int(r["alpha_compared"]))) for r in rows("times.csv", GLOBINS)]
    k = sum(t * d for _, t, d in pts) / sum(t * t for _, t, _ in pts)
    pair = -math.log(1 - 77 / 139)
    assert len(pts) == 8 and round(k, 4) == 0.0015 and round(pair, 2) == 0.81 and abs(pair / k - 540) < 1
    f.axes(range(0, 601, 100), (0, 0.2, 0.4, 0.6, 0.8, 1), "time since the last common ancestor (million years)", "changes for each place")
    f.curve(lambda t: k * t, 0, 600, color="accent")
    f.guide((0, pair), (pair / k, pair), (pair / k, 0), color="ink")
    say(c, *f(12, pair + 0.055), "human alpha and human beta", pos="right", gap=0)
    for name, t, d in pts:
        f.dot(t, d, r=2.8)
        if WHERE[name]:
            u, v, pos = WHERE[name]
            say(c, *f(t + u, d + v), "horse and cattle" if name == "horse" else name, pos=pos, gap=0)

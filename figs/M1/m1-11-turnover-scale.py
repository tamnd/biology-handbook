"""M1, Chapter 11, fig:m1-11-turnover-scale (section 5). Turnover numbers on a scale of powers of ten."""

import math

from _m1_11 import Plot, say, w
from bhb.figlib import figure

W, H = w(1), 3.1
# rounds per second: Milo and Phillips 2015, Flamholz 2019, Bar-Even 2011, Zhou 2016, De Luca 2015
ROWS = [("restriction enzymes", (0.01, 0.1), "10 to 100 s"), ("spinach rubisco", (3,), "0.3 s"), ("middle of 1,942", (10,), "0.1 s"),
        ("bacterial invertase", (746,), "1.3 ms"), ("carbonic anhydrase", (4.4e6,), "0.2 µs")]


@figure("m1-11-turnover-scale", size=(W, H), aspect="equal",
        alt="A chart with the rounds in a second along the bottom, from 0.01 to 10 million, each step ten times the last. Five rows. Restriction enzymes: a bar from "
            "0.01 to 0.1, 10 to 100 seconds for a round. Spinach rubisco: a dot at 3, 0.3 seconds. The middle of 1,942 values: a dot at 10, 0.1 seconds. A bacterial "
            "invertase: a dot at 746, 1.3 milliseconds. A carbonic anhydrase from a hot spring: a dot at 4.4 million, 0.2 microseconds.")
def scale(c):
    c.view(0, W, 0, H)
    f = Plot(c, (1.52, 0.56, W - 0.16, 2.92), (-2, 7), (0, 5))
    a, b, d, _ = f.box
    c.path([(a, b), (d, b)], width=0.8)
    for k in range(-2, 8):
        x = f(k, 0)[0]
        c.path([(x, b), (x, b - 0.05)], width=0.8)
        if k % 2 == 0:
            say(c, x, b - 0.18, rf"$10^{{{k}}}$" if k else "$1$")
    say(c, (a + d) / 2, 0.13, "rounds in a second")
    for k, (name, v, words) in enumerate(ROWS):
        ys = f(0, 4.35 - k)[1]
        xs = [f(math.log10(q), 0)[0] for q in v]
        c.path([(a, ys), (d, ys)], color="muted", width=0.5)
        say(c, a - 0.10, ys, name, pos="left", gap=0)
        if len(xs) == 2:
            c.path([(xs[0], ys), (xs[1], ys)], color="protein", width=5.0)
        elif name.startswith("middle"):
            c.circle((xs[0], ys), 0.065, fill="white", color="protein", width=1.8)
        else:
            c.circle((xs[0], ys), 0.06, fill="protein", color="protein")
        far = xs[0] > d - 0.9
        say(c, xs[0] + (0.06 if far else -0.05), ys + 0.17, words, pos="left" if far else "right", gap=0)

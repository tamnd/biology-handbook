"""A2, Chapter 6, fig:a2-06-speeds (01-how-fast-is-a-touch.md). Part a: the results of 1850 to 1869 from Schmidgen 2002. Part b: single fibres of people from Nagi and others 2019, and the largest motor fibres from the BioNumbers book."""

from _a2_06 import SHADE, say, w
from bhb.figlib import figure

W, H = w(1), 2.75
OLD = [(1850, 62.1), (1850, 61.0), (1861, 34), (1865, 26), (1867, 33.9), (1869, 64.6)]
NOW = [("largest motor", 80, 120), ("touch", 34, 40), ("fast pain", 33.5, 33.5), ("slow pain", 1, 1)]


@figure("a2-06-speeds", size=(W, H), aspect="equal",
        alt="Panel a: speeds of human nerves as measured between 1850 and 1869. Dots at 62.1 and 61.0 for 1850, 34 for 1861, 26 for 1865, 33.9 for 1867 and 64.6 for 1869, on a scale "
            "from 0 to 80 metres per second. Panel b: bars for speeds measured in single fibres of people today. Touch fibres from 34 to 40 metres per second, fast pain fibres about "
            "33.5, slow pain fibres about 1. Above them a bar for the largest motor fibres from 80 to 120, on a scale from 0 to 120.")
def speeds(c):
    c.view(0, W, 0, H)
    # part a
    x0, x1, y0, y1 = 0.42, 2.40, 0.56, 2.32
    X = lambda t: x0 + 0.14 + (t - 1850) / 20 * (x1 - x0 - 0.24)      # noqa: E731
    Y = lambda v: y0 + v / 80 * (y1 - y0)                             # noqa: E731
    say(c, 0.02, H - 0.12, "(a)~metres per second", pos="right")
    for v in (0, 20, 40, 60, 80):
        c.segment((x0, Y(v)), (x1, Y(v)), color="light" if v else "ink", width=0.6 if v else 1.0)
        say(c, x0 - 0.05, Y(v), f"{v}", pos="left")
    for t in (1850, 1860, 1870):
        c.segment((X(t), y0), (X(t), y0 - 0.05), color="ink", width=0.8)
        say(c, X(t), y0 - 0.17, f"{t}")
    say(c, (x0 + x1) / 2, 0.16, "year")
    for t, v in OLD:
        d = {62.1: -0.05, 61.0: 0.05}.get(v, 0)
        c.circle((X(t) + d, Y(v)), 0.055, fill="accent", color="ink", width=0.6)
    # part b
    b0, b1 = 3.78, W - 0.14
    V = lambda v: b0 + v / 120 * (b1 - b0)                            # noqa: E731
    say(c, 2.72, H - 0.12, "(b)~metres per second", pos="right")
    for v in (0, 40, 80, 120):
        c.segment((V(v), y0 - 0.05), (V(v), y0 if v else 2.30), color="ink", width=0.8 if v else 1.0)
        say(c, V(v), y0 - 0.17, f"{v}")
    c.segment((b0, y0), (b1, y0), color="ink", width=1.0)
    for k, (words, a, b) in enumerate(NOW):
        y = 2.06 - 0.42 * k
        say(c, b0 - 0.08, y, words, pos="left")
        if b > a:
            c.polygon([(V(a), y - 0.10), (V(b), y - 0.10), (V(b), y + 0.10), (V(a), y + 0.10)], fill=SHADE, color="ink", width=1.0)
        else:
            c.circle((V(a), y), 0.055, fill="accent", color="ink", width=0.6)
        what = f"{a} to {b}" if b > a else f"about {a}"
        if a == 80:
            say(c, V(76), y, what, pos="left")
        else:
            say(c, V(b) + 0.09, y, what, pos="right")

"""F12, Chapter 16, fig:f12-16-two-ways (section 3). 18 percent more, and 56 and 66 of 1,000 people (Cancer Research UK, 2015)."""

from _f12_16 import GREY, RED, SOFT, field, head, say, w
from bhb.figlib import figure

W, H = w(1), 2.44
X = 1.60
STEP = 0.0415


@figure("f12-16-two-ways", size=(W, H), aspect="equal",
        alt="One risk told in two ways. Left, the loud way: two bars without a scale, the second a little higher, with the words 18 percent more risk. Right, the way with people: two fields of 1,000 dots "
            "each. In the first, for people who eat the least processed meat, 56 dots are coloured. In the second, for those who eat the most, 66 are coloured. Under them: 10 more of 1,000, over a whole life.")
def two_ways(c):
    c.view(0, W, 0, H)
    c.segment((X, 0.06), (X, H - 0.06), color="light", width=0.9)
    head(c, X / 2, H - 0.14, "The loud way")
    head(c, (X + W) / 2, H - 0.14, "The way with people")
    base, tall = 0.62, 1.18
    c.polygon([(0.30, base), (0.68, base), (0.68, base + tall), (0.30, base + tall)], fill=SOFT, color="ink", width=1.0)
    c.polygon([(0.88, base), (1.26, base), (1.26, base + 1.18 * tall), (0.88, base + 1.18 * tall)], fill=RED, color="ink", width=1.0)
    c.segment((0.14, base), (1.42, base), color="ink", width=1.2)
    head(c, X / 2, 0.43, "18 percent more", color="accent")
    say(c, X / 2, 0.25, "risk", color="accent")
    cols, rows = 40, 25
    for x0, n, words in ((X + 0.14, 56, "least processed meat"), (W - 0.03 - cols * STEP, 66, "most processed meat")):
        pts = field(x0, 0.94, cols, rows, STEP)[::-1]
        assert len(pts) == 1000
        c.stipple(pts[n:], 0.021, color=GREY)
        c.stipple(pts[:n], 0.033, color="accent")
        m = x0 + cols * STEP / 2
        say(c, m, H - 0.36, words)
        head(c, m, 0.79, f"{n} of 1,000")
    head(c, (X + W) / 2, 0.43, "10 more of 1,000", color="accent")
    say(c, (X + W) / 2, 0.25, "over a whole life", color="accent")

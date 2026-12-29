"""P1, Chapter 11, fig:p1-11-dormancy (section 4). Where water enters a bean, and what a scratch does to a hard seed (Soltani and others 2021)."""

from _p1_11 import COAT, PALE, lead, oval, say, w
from bhb.figlib import figure

W, H = w(1), 2.7
VW, VH = 2.60, 2.30
ROWS = [("quick line,", "whole", 77), ("hard line,", "whole", 25), ("hard line,", "scratched", 100)]


@figure("p1-11-dormancy", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Panel a: a bean seen from its hollow side. In the middle lies the long pale scar of its stalk. On one side of the scar is a small hole, on the other side "
            "a small raised spot, the lens, where an arrow shows water going in. Panel b: three upright bars, the percent of seeds that had germinated after 48 hours. Quick line, whole: about 77. "
            "Hard line, whole: 25. Hard line, scratched: 100.")
def dormancy(a, b):
    for c in (a, b):
        c.view(0, VW, 0, VH)
    a.polygon(oval(1.26, 1.10, 0.90, 0.56), fill=COAT, color="ink", width=1.1)
    a.polygon(oval(1.26, 1.10, 0.24, 0.085), fill="white", color="ink", width=0.9)
    a.path([(1.06, 1.10), (1.46, 1.10)], color="ink", width=0.6)
    a.point((0.88, 1.10), color="ink", r=1.8)
    a.polygon(oval(1.66, 1.10, 0.075, 0.095), fill=PALE, color="ink", width=0.9)
    a.path([(1.66, 1.17), (1.66, 1.03)], color="ink", width=0.6)
    a.arrow((2.46, 1.52), (1.77, 1.16), color="water", width=1.6)
    say(a, 2.58, 1.70, "water", pos="left")
    say(a, 1.26, 2.12, "scar of the stalk")
    lead(a, (1.26, 2.01), (1.26, 1.20))
    say(a, 0.30, 0.18, "hole")
    lead(a, (0.40, 0.28), (0.86, 1.06))
    say(a, 2.10, 0.18, "lens")
    lead(a, (2.04, 0.28), (1.70, 1.00))
    a.caption = "the hollow side of a bean"
    x0, y0, top = 0.42, 0.50, 1.98
    k = (top - y0) / 100
    for v in range(0, 101, 25):
        b.path([(x0, y0 + v * k), (VW, y0 + v * k)], color="light", width=0.6)
        say(b, x0 - 0.05, y0 + v * k, f"{v}", pos="left")
    for i, (r, s, v) in enumerate(ROWS):
        x = x0 + 0.38 + 0.73 * i
        b.polygon([(x - 0.20, y0), (x + 0.20, y0), (x + 0.20, y0 + v * k), (x - 0.20, y0 + v * k)], fill=PALE if s == "whole" else COAT, color="ink", width=0.9)
        say(b, x, y0 + v * k - 0.12, f"{v}")
        say(b, x, 0.35, r)
        say(b, x, 0.14, s)
    b.path([(x0, y0), (VW, y0)], color="ink", width=0.9)
    say(b, 0.10, 2.20, r"germinated after 48 h (\%)", pos="right")
    b.caption = "the hard coat and a scratch"

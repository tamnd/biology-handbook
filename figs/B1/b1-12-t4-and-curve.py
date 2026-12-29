"""B1, Chapter 12, fig:b1-12-t4-and-curve (section 5). (a) Phage T4 to scale. (b) One-step curves from the values of Rabinovitch and co-workers (1999)."""

import numpy as np

from _b1_12 import CODE, bar, lead, phage, say, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.95
WA, WB, HP = 2.10, 3.10, 2.62
NM = 0.0086
# food: (first complete phage, its spread, burst, its spread, phages in a minute)
FOOD = {"rich": (18.3, 3.4, 23.6, 4.3, 46.6), "poor": (27.5, 5.0, 40.9, 11.1, 4.3)}


def share(x):
    """The share of a normal distribution below x."""
    from math import erf
    return np.array([(1 + erf(v / 2 ** 0.5)) / 2 for v in np.atleast_1d(x)])


def curves(nu, s, mu, r, rate):
    """Time, all complete phages for a cell, and those outside. All: cells that have begun to complete phages minus cells that have burst, times the rate."""
    t = np.linspace(-30, 75, 2101)
    inside = share((t - nu) / s) - share((t - mu) / r)
    total = np.cumsum(inside) * (t[1] - t[0]) * rate
    # the normal distributions of the paper overlap a little at the start: a phage outside is also one of all
    return t, total, np.minimum(share((t - mu) / r) * rate * (mu - nu), np.maximum(total, 0))


@figure("b1-12-t4-and-curve", size=(W, H), aspect="equal", panels=2, cols=2, ratios=(WA, WB),
        alt="Panel a: phage T4 with a long six-sided head, a striped tail, a plate and six bent legs, beside a bar of 50 nanometres. Panel b: a graph of phages for "
            "each infected cell against minutes after infection, from 0 to 60. In rich food a dashed line for phages inside and outside leaves the ground after "
            "about 12 minutes and levels at 247 after about 32. A solid line for phages outside follows about two minutes later to the same height. In poor food both "
            "lines rise later and reach only about 58.")
def two(a, b):
    a.view(0, WA, 0, HP)
    x, y = 1.05, 0.66
    phage(a, x, y, NM, width=1.0, leg_width=1.4)
    say(a, 0.02, 2.05, "head", pos="right")
    lead(a, (0.40, 2.05), (x - 0.30, 2.05))
    say(a, 0.02, 1.42, "tail", pos="right")
    lead(a, (0.34, 1.42), (x - 0.12, 1.30))
    say(a, 2.08, 1.42, "leg", pos="left")
    lead(a, (1.84, 1.36), (1.68, 0.92))
    say(a, 1.05, 0.30, "plate")
    lead(a, (x, 0.39), (x, y - 0.10))
    bar(a, 1.72, 2.30, 50 * NM, "50 nm")
    a.caption = "phage T4"

    b.view(0, WB, 0, HP)
    f = ph.Frame(b, (0, 60), (0, 270), box=(0.42, 0.42, WB - 0.14, HP - 0.36))
    f.axes(x="", y="", xticks=[0, 20, 40, 60], yticks=[0, 100, 200], over=0.08, grid=False)
    say(b, 0.02, HP - 0.10, "phages for each cell", pos="right")
    say(b, WB - 0.02, 0.10, "minutes", pos="left")
    for name, col in (("rich", "accent"), ("poor", "ink")):
        t, total, out = curves(*FOOD[name])
        k = (t >= 0) & (t <= 60)
        k &= np.arange(len(t)) % 5 == 0
        b.path(f.pts(t[k], np.maximum(total[k], 0)), color=col, width=1.2, dash="dashed")
        b.path(f.pts(t[k], out[k]), color=col, width=1.6)
    p = f.pts([50, 50], [222, 80])
    say(b, *p[0], "rich food", color="accent")
    say(b, *p[1], "poor food")
    b.caption = "one step"

"""A2, Chapter 14, fig:a2-14-acid (section 6). One man before an acid load and on its fourth day.

Subject P (ref sartorius1949): bicarbonate 24.4 and 10.3 mmol/L, carbon dioxide 41.0 and 23.9 mmHg, pH 7.40 and 7.25. The open point is calculated: 6.1 + log10(10.3/(0.03 x 41))."""

import math

from _a2_14 import BLOOD, box, head, say, w

from bhb.figlib import figure, tint

W, H = w(1), 2.95
NOBREATH = 6.1 + math.log10(10.3 / (0.03 * 41.0))
assert round(NOBREATH, 2) == 7.02


@figure("a2-14-acid", size=(W, H), aspect="equal",
        alt="Panel a: pairs of bars for one man before the load and on day 4. Bicarbonate falls from 24.4 to 10.3 millimoles for each litre, and the pressure of carbon dioxide falls from 41.0 to 23.9 millimetres of mercury. "
            "Panel b: a scale of pH from 6.9 to 7.5 with a grey band from 7.35 to 7.45. A filled point at 7.40 is before the load, a filled point at 7.25 is day 4, and an open point at 7.02 is the calculated value without the extra breath. "
            "An arrow from the open point to the filled point is named breath, and an arrow from 7.25 back to 7.40 is named kidneys.")
def acid(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right", gap=0)
    y0, unit = 0.40, 1.80 / 45
    for x, name, u, vals in ((0.30, "bicarbonate", "(mmol/L)", (24.4, 10.3)), (1.62, "carbon dioxide", "(mmHg)", (41.0, 23.9))):
        c.path([(x - 0.04, y0), (x + 0.98, y0)], color="ink", width=1.2)
        for k, v in enumerate(vals):
            a = x + 0.06 + 0.46 * k
            box(c, a, y0, a + 0.36, y0 + v * unit, tint("energy", 0.72) if k else tint("water", 0.55), "ink", 0.9)
            say(c, a + 0.18, y0 + v * unit + 0.11, f"{v:.1f}")
            say(c, a + 0.18, y0 - 0.13, "day 4" if k else "before")
        say(c, x + 0.47, 2.60, name)
        say(c, x + 0.47, 2.42, u)
    # (b)
    say(c, 2.92, H - 0.12, "(b)", pos="right", gap=0)
    lo, hi = 0.27, 2.57
    at = lambda v: lo + (hi - lo) * (v - 6.9) / 0.6
    x = 3.52
    box(c, x - 0.10, at(7.35), W - 0.05, at(7.45), tint("ink", 0.86), None)
    c.path([(x, lo), (x, hi)], color="ink", width=1.2)
    for k in range(7):
        v = 6.9 + 0.1 * k
        c.path([(x - 0.06, at(v)), (x, at(v))], color="ink", width=0.9)
        say(c, x - 0.10, at(v), f"{v:.1f}", pos="left", gap=0)
    head(c, x, hi + 0.16, "pH")
    p = x + 0.34
    c.arrow((p, at(NOBREATH) + 0.08), (p, at(7.25) - 0.08), color="ink", width=1.8)
    c.arrow((p, at(7.25) + 0.08), (p, at(7.40) - 0.08), color="ink", width=1.8)
    for v, filled in ((7.40, True), (7.25, True), (NOBREATH, False)):
        c.circle((p, at(v)), 0.07, fill=BLOOD if filled else "white", color=BLOOD, width=1.6)
    say(c, p + 0.16, at(7.40), "7.40 before", pos="right", gap=0)
    say(c, p + 0.16, at(7.25), "7.25 on day 4", pos="right", gap=0)
    say(c, p + 0.16, at(NOBREATH), "7.02 with no", pos="right", gap=0)
    say(c, p + 0.16, at(NOBREATH) - 0.18, "extra breath", pos="right", gap=0)
    say(c, p + 0.30, at(7.325), "kidneys", pos="right", gap=0)
    say(c, p + 0.30, at(7.135), "breath", pos="right", gap=0)

"""F5, Chapter 7, fig:f5-07-walk-strip, the strip of mech:f5-07-walk. The weak loop (k = 95 per hour) is walked through
the signals 2, 6, 8, 6, 3 and 2. The numbers are made up.
"""

from _f5_07 import CODE, WEAK, Plot, folded, rests, signal, turns, w  # noqa: F401
from bhb.figlib import figure

PANELS = 6   # one panel for each step of mech:f5-07-walk
STEPS = ((2, "off", None), (6, "off", None), (8, "on", "up"), (6, "on", None), (3, "on", None), (2, "off", "down"))


@figure("f5-07-walk-strip", size=(w(1), 3.6), aspect="equal",
        alt="Six small graphs of the copies against the signal. In each the same curve runs right at the bottom, folds"
            " back to the left as a dashed line and runs right again at the top. A dot marks the cell. It is at the"
            " bottom at the signals 2 and 6, jumps to the top at 8, stays at the top at 6 and 3, and falls to the"
            " bottom at 2.")
def walk_strip(c):
    W = w(1)
    c.view(0, W, 0, 3.6)
    for n, (s, state, jump) in enumerate(STEPS):
        px, py = 0.42 + 1.72 * (n % 3), 2.05 if n < 3 else 0.42
        pl = Plot(c, px, py, 1.28, 0.92, 0, 10, 0, 160)
        pl.axes((0, 5, 10), (0, 100) if n % 3 == 0 else (), "signal" if n > 2 else "", "", xgap=0.32)
        c.text((px - 0.02, py + 1.16), f"\\strut ({'abcdef'[n]}) signal {s}: {state}", pos="right", gap=0)
        folded(pl, WEAK, color="ink", width=0.9)
        r = rests(s, WEAK)
        x = r[0] if state == "off" else r[-1]
        c.segment(pl.p(s, 0), pl.p(s, 160), color="muted", width=0.4, dash="dotted")
        if jump:
            old = 34 if jump == "up" else 90
            c.segment(pl.p(s, old), (pl.x(s), pl.y(x) + (-0.07 if jump == "up" else 0.07)), color="accent", width=1.3,
                      arrow="->")
        c.point(pl.p(s, x), color="accent", r=3)
    c.text((0.05, 3.48), "\\strut copies in the cell, against the signal in copies per hour", pos="right", gap=0,
           color="mutedtext")

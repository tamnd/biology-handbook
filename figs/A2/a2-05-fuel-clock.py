"""A2, Chapter 5, fig:a2-05-fuel-clock (section 6). The share of the energy made with oxygen in a hardest effort, from Gastin and Suppiah."""

import math

from _a2_05 import FAINT, SHADE, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.1
DATA = ((5, 5), (10, 9), (15, 14), (20, 18), (30, 25), (45, 34), (60, 42), (75, 49), (90, 54), (120, 62), (180, 72), (240, 78), (300, 81), (600, 89), (900, 94))
EVEN = 78.6            # seconds, where both shares are 50 percent
ALT = ("A graph with the duration of a hardest possible effort on the horizontal axis, from 5 seconds to 15 minutes with equal steps for equal factors, and the "
       "share of the energy on the vertical axis, from 0 to 100 percent. Fifteen dots with a line through them rise from 5 percent at 5 seconds over 42 at one "
       "minute to 94 at 15 minutes. The area below the line is marked with oxygen, the area above it without oxygen. A dashed line marks the point at 79 seconds "
       "where both are 50 percent.")


@figure("a2-05-fuel-clock", size=(W, H), aspect="equal", alt=ALT)
def clock(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (math.log10(5), math.log10(900)), (0, 100), box=(0.52, 0.58, W - 0.14, H - 0.34))
    p = [f(math.log10(t), v) for t, v in DATA]
    c.polygon([f(math.log10(5), 0), *p, f(math.log10(900), 0)], fill=SHADE, color=None)
    c.polygon([f(math.log10(5), 100), *p, f(math.log10(900), 100)], fill=FAINT, color=None)
    for t, words in ((5, "5 s"), (10, "10 s"), (30, "30 s"), (60, "1 min"), (120, "2 min"), (300, "5 min"), (900, "15 min")):
        x, y = f(math.log10(t), 0)
        c.segment((x, y), (x, y - 0.05), color="ink", width=0.8)
        say(c, x if t < 900 else x - 0.06, y - 0.16, words)
    for v in (0, 25, 50, 75, 100):
        x, y = f(math.log10(5), v)
        c.segment((x, y), (x - 0.05, y), color="ink", width=0.8)
        say(c, x - 0.07, y, f"${v}$", pos="left")
    c.path([f(math.log10(5), 100), f(math.log10(5), 0), f(math.log10(900), 0)], color="ink", width=1.0)
    e = math.log10(EVEN)
    c.path([f(math.log10(5), 50), f(e, 50), f(e, 0)], color="ink", width=0.9, dash="dashed")
    c.path(p, color="accent", width=1.8)
    for q in p:
        c.circle(q, 0.042, fill="accent", color="white", width=0.6)
    say(c, *f(math.log10(260), 28), "with oxygen")
    say(c, *f(math.log10(16), 76), "without oxygen")
    say(c, *f(e + 0.03, 7), "79 s", pos="right")
    say(c, 0.02, H - 0.13, "share of the energy (percent)", pos="right")
    say(c, (0.52 + W - 0.14) / 2, 0.14, "duration of a hardest effort")

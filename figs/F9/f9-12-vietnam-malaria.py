"""F9, Chapter 12, fig:f9-12-vietnam-malaria (05-malaria-work-in-vietnam.md). Cases and deaths of malaria in Vietnam, from data/F9/vietnam-malaria."""

import math

from _f9_12 import MALARIA, rows, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.4
POWERS = ["1", "10", "100", "1,000", "10,000", "100,000", "1,000,000"]


@figure("f9-12-vietnam-malaria", size=(W, H), aspect="equal",
        alt="A chart of malaria in Vietnam from 1990 to 2025 with a scale on which each step upwards is ten times more. Cases: a lone dot at 1,672,000 in 1991, then a line that "
        "falls from 274,910 in 2000 to 246 in 2025, with a small rise in 2010. Deaths: a lone dot at 4,650 in 1991, then dots from 142 in 2000 to 2 in 2025. Years with no "
        "deaths, 2019, 2021 and 2024, are marked at the foot.")
def vietnam_malaria(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (1989, 2026), (-0.5, 6.5), box=(0.80, 0.40, W - 0.14, H - 0.12))
    for k in range(0, 7):
        c.segment(f(1989, k), f(2026, k), color="light", width=0.6)
        x, y = f(1989, k)
        say(c, x - 0.06, y, POWERS[k], pos="left")
    a, b = f(1989, -0.5), f(2026, 6.5)
    c.path([(a[0], b[1]), a, (b[0], a[1])], color="ink", width=1.1)
    for year in range(1990, 2026, 5):
        x, y = f(year, -0.5)
        c.segment((x, y), (x, y - 0.05), color="ink", width=1.0)
        say(c, x, y - 0.17, str(year))
    table = [(int(r["year"]), int(r["cases"]), int(r["deaths"])) for r in rows(MALARIA)]
    pts = [f(y, math.log10(n)) for y, n, _ in table]
    c.path(pts, color="accent", width=1.6)
    for p in pts:
        c.circle(p, 0.030, fill="accent", color="ink", width=0.5)
    c.circle(f(1991, math.log10(1672000)), 0.042, fill="accent", color="ink", width=0.7)
    c.circle(f(1991, math.log10(4650)), 0.042, fill="white", color="ink", width=1.1)
    for y, _, d in table:
        if d:
            c.circle(f(y, math.log10(d)), 0.033, fill="white", color="ink", width=1.0)
        else:
            u, v = f(y, -0.27)
            c.segment((u - 0.04, v - 0.04), (u + 0.04, v + 0.04), color="ink", width=1.2)
            c.segment((u - 0.04, v + 0.04), (u + 0.04, v - 0.04), color="ink", width=1.2)
    x, y = f(1991.6, math.log10(1672000))
    say(c, x, y + 0.02, "1,672,000 cases, 1991", pos="right")
    x, y = f(1991.6, math.log10(4650))
    say(c, x, y, "4,650 deaths, 1991", pos="right")
    x, y = f(2009.5, 5.24)
    say(c, x, y, "cases", pos="right", color="accent")
    x, y = f(2003.2, 1.36)
    say(c, x, y, "deaths", pos="left")
    x, y = f(2018.2, -0.27)
    say(c, x, y, "a year with no deaths", pos="left")

"""M2, Chapter 15, fig:m2-15-long-fast. Five weeks without food, in hospital (Owen and co-workers 1967 and 1969)."""

import math

from _m2_15 import bar, frame, inch, lines, table
from bhb.figlib import figure, tint

X0, WIDE = 0.0, 2.46


def day(d):
    return 36.5 if "-" in d[1:] else float(d)


def levels(c):
    at = frame(c, X0, 1.95, WIDE, 1.2, (0, 7, 14, 21, 28, 35), (0, 2, 4, 6, 8), 39, 8.4)
    rows = [r for r in table("five-weeks.csv") if r["quantity"] in ("glucose", "acetoacetate", "3-hydroxybutyrate")]
    got = {}
    for r in rows:
        got.setdefault(r["quantity"], []).append((day(r["day"]), float(r["mean"]), float(r["sem"])))
    ketone = [(a[0], a[1] + b[1], math.hypot(a[2], b[2])) for a, b in zip(got["acetoacetate"], got["3-hydroxybutyrate"], strict=True)]
    for pts, col, hollow in ((got["glucose"], "series1", False), (ketone, "series3", True)):
        c.path([at(d, m) for d, m, _ in pts], color=col, width=1.6)
        for d, m, s in pts:
            q = at(d, m)
            bar(c, q[0], at(d, m - s)[1], at(d, m + s)[1], color=col)
            c.circle(q, 0.036, n=24, fill="white" if hollow else col, color=col, width=1.0, layer=5)
    c.text(at(29, 5.0), "glucose", color="series1")
    c.text(at(10.3, 6.9), "ketone bodies", color="series3")
    c.text((X0 - 0.12, 3.33), "in the blood, mmol/L", pos="right")


def nitrogen(c):
    at = frame(c, X0, 0.0, WIDE, 1.05, (0, 7, 14, 21, 28, 35), (0, 10, 20, 30), 39, 30, xmin=-7)
    for r in table("nitrogen.csv"):
        d, g = float(r["day"]), float(r["g_per_day"])
        fed = r["food"] == "yes"
        p, q = at(d - 0.38, 0), at(d + 0.38, g)
        c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill="white" if fed else tint("series4", 0.35), color="muted" if fed else "series4", width=0.6)
    c.text(at(-6.6, 33.4), "with food", pos="right")
    c.text(at(19, 17), "without food", color="series4")
    c.text((X0 - 0.12, 1.42), "nitrogen in the urine, g/day", pos="right")
    c.text((X0 + WIDE / 2, -0.32), "day of the fast")


def brain_fuel(c):
    x, y0, high = 3.42, 0.25, 2.55
    for k, (title, parts) in enumerate((("with|food", [("glucose", 100, "series1")]),
                                        ("after 5 to|6 weeks", [("glucose", 28, "series1"), ("ketone|bodies", 58, "series3"), ("amino|acids", 14, "series4")]))):
        a, y = x + 0.95 * k, y0
        for name, share, col in parts:
            h = high * share / 100
            c.polygon([(a - 0.4, y), (a + 0.4, y), (a + 0.4, y + h), (a - 0.4, y + h)], fill=tint(col, 0.72), color=col, width=1.0)
            lines(c, (a, y + h / 2 + (0.09 if share == 28 else 0.17 if share == 58 else 0)), name)
            if 20 < share < 90:
                c.label((a, y + h / 2 - (0.12 if share == 28 else 0.2)), rf"{share}\,\%", pos="center")
            elif share < 20:
                c.label((a + 0.43, y + h / 2), rf"{share}\,\%", pos="right")
            y += h
        lines(c, (a, 0.0), title)
    lines(c, (x + 0.47, 3.2), "what the brain burns,|by its use of oxygen")


@figure(
    "m2-15-long-fast",
    size=(5.12, 3.6),
    alt=(
        "Three diagrams. Left above, against the days of the fast from 0 to 36: glucose falls from 4.8 to 3.6 in three days and"
        " then stays level near 3.7; ketone bodies rise from 0.1 to 1.6 on day 3, 5.3 on day 10 and 7.2 at the end; small bars"
        " show the standard error. Left below: nitrogen in the urine of one man, 23 grams a day while he ate, about 12 in the"
        " first week, falling to about 4 in the fifth. Right: two columns for the fuel of the brain by the oxygen that it uses."
        " With food: glucose all of it. After five to six weeks: glucose 28 percent, ketone bodies 58, amino acids 14."
    ))
def fast(c):
    inch(c)
    levels(c)
    nitrogen(c)
    brain_fuel(c)

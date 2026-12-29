"""M2, Chapter 15, fig:m2-15-meal-curves. Four curves after a small mixed meal (Meek and co-workers 2021)."""

import numpy as np
from _m2_15 import frame, inch, table
from bhb.figlib import BACK, figure

WIDE, HIGH = 2.15, 1.02
PANELS = [("glucose", "glucose, mmol/L", (0, 5, 10), 10.5), ("insulin", "insulin, pmol/L", (0, 500, 1000, 1500), 1650),
          ("glucagon", "glucagon, pmol/L", (0, 25, 50, 75), 0), ("fatty acids", "fatty acids, mmol/L", (0, 0.5, 1), 0)]


@figure(
    "m2-15-meal-curves",
    size=(5.35, 3.35),
    alt=(
        "Four small diagrams with the time after the meal from 0 to 240 minutes. Each has a line for the middle person and a grey"
        " band for 95 percent of the people. Glucose: 5.3 at the start, 6.3 at 30 minutes, 5 from 60 minutes on. Insulin: 45 at"
        " the start, 370 at 30 minutes, back to 30 at 240. Glucagon: 22 at the start, 36 at 15 minutes, then 23 to 30. Fatty"
        " acids: 0.36 at the start, 0.06 at 90 minutes, 0.44 at 240."
    ))
def curves(c):
    inch(c)
    rows = table("meal.csv")  # two lower limits of insulin could not be read: they lie between 0 and 30, within the line
    for k, (what, title, ys, top) in enumerate(PANELS):
        x0, y0 = 2.78 * (k % 2), -1.72 * (k // 2)
        r = np.array([[float(q[n] or 15) for n in ("minutes", "median", "low", "high")] for q in rows if q["quantity"] == what])
        top = top or 1.06 * max(r[:, 3].max(), ys[-1])
        at = frame(c, x0, y0, WIDE, HIGH, (0, 60, 120, 180, 240), ys, 240, top)
        band = [at(a, b) for a, b in zip(r[:, 0], r[:, 2], strict=True)] + [at(a, b) for a, b in zip(r[::-1, 0], r[::-1, 3], strict=True)]
        c.polygon(band, fill="#DDE1E7", color=None, layer=BACK)
        c.path([at(a, b) for a, b in zip(r[:, 0], r[:, 1], strict=True)], color="accent", width=1.7)
        for a, b in zip(r[:, 0], r[:, 1], strict=True):
            c.circle(at(a, b), 0.026, n=16, fill="accent", color="accent", width=0.4)
        c.text((x0 - 0.1, y0 + HIGH + 0.16), title, pos="right")
    c.text((2.45, -2.05), "minutes after the meal")

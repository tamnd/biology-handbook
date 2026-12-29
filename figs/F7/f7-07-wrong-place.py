"""F7, Chapter 7, fig:f7-07-wrong-place. Five bands that do not stand where the mass of the chain puts them."""

import numpy as np
from _f7_07 import CODE, fall, inch, rows, slab, stain, well  # noqa: F401
from bhb.figlib import figure, tint

MARKS = (150, 100, 75, 50, 25, 15)
LANES = [("sugars", 61, None), ("many|acids", 26.5, 38), ("still|folded", 72, 60), ("an end|lost", 102, 78), ("two in|one", 45, 45)]


@figure(
    "f7-07-wrong-place",
    size=(5.3, 3.35),
    alt=(
        "A pale gel with six lanes. The marks at the left are 150, 100, 75, 50, 25 and 15 thousand. In the other lanes a dashed orange "
        "line shows where the mass of the bare chain belongs. The protein with sugars is a broad smear from 100 to 140, "
        "with its line at 61. The protein with many acids has its band at 38 and its line at 26.5. The protein that is still folded stands "
        "below its line. The protein that lost an end stands below its line. The last band stands on its line and is drawn in two colours."
    ))
def wrong(c):
    inch(c)
    top, low, wide = 0.0, -2.7, 0.74

    def y(mass):
        return top - 0.12 - (top - low - 0.12) * fall(mass) / 60

    slab(c, 0, 6 * wide, top, low, dark=False)
    for m in MARKS:
        stain(c, wide / 2, y(m), 0.75, 0.46)
        c.text((-0.05, y(m)), f"${m}$", pos="left")
    rows(c, wide / 2, top + 0.12, "marks|(1,000)")
    for k, (name, true, seen) in enumerate(LANES):
        x = wide * (k + 1.5)
        well(c, x, top, 0.46, dark=False)
        rows(c, x, top + 0.12, name)
        c.segment((x - 0.33, y(true)), (x + 0.33, y(true)), color="series2", width=1.2, dash="dashed")
        if seen is None:
            edges = np.geomspace(100, 140, 41)
            for a, b in zip(edges[:-1], edges[1:], strict=True):
                s = 0.12 + 0.75 * np.exp(-(((a + b) / 2 - 119) / 12) ** 2)
                c.polygon([(x - 0.25, y(a) - 0.004), (x + 0.25, y(a) - 0.004), (x + 0.25, y(b)), (x - 0.25, y(b))], fill=tint("series1", 1 - float(s)), color=None)
        elif name.startswith("two"):
            stain(c, x - 0.125, y(seen), 0.9, 0.25, color="series1")
            stain(c, x + 0.125, y(seen), 0.9, 0.25, color="series3")
        else:
            stain(c, x, y(seen), 0.95, 0.5, color="series1")

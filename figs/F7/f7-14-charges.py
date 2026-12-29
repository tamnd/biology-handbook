"""F7, Chapter 14, fig:f7-14-charges. One peptide with one, two and three extra protons, calculated from its atoms."""

import numpy as np
from _f7_14 import BLUE, CODE, PROTON, STAR, Plot, head, inch, isotopes, mass, say  # noqa: F401
from bhb.figlib import figure

W, H = 5.29, 2.75
STEP = 1.00335  # the mass of carbon-13 less that of carbon-12


@figure(
    "f7-14-charges",
    size=(W, H),
    alt=(
        "Three small spectra of one peptide, calculated. With one extra proton its peaks stand at 1753.8, 1754.8, 1755.8 and so on, a distance of 1 apart. With two extra protons they begin at 877.4 and stand 1/2 apart. "
        "With three they begin at 585.3 and stand 1/3 apart. In each panel the first peak is the tallest and the others fall from left to right."
    ))
def charges(c):
    inch(c, W, H)
    dist = isotopes(STAR)
    dist = dist / dist.max()
    for k, (z, name) in enumerate(((1, "one proton"), (2, "two protons"), (3, "three protons"))):
        x0 = 0.12 + 1.77 * k
        first = mass(STAR) / z + PROTON
        lo = first - 0.6
        f = Plot(c, (x0, 0.62, x0 + 1.55, 1.95), (lo, lo + 5.4), (0, 1.0))
        ticks = [first, first + 3 * STEP]
        f.axes(ticks, None, xnames=[f"{t:.1f}" for t in ticks], tip=0.04)
        xs = np.linspace(lo + 0.02, lo + 5.3, 700)
        ys = sum(p * np.exp(-0.5 * ((xs - first - i * STEP / z) / 0.026) ** 2) for i, p in enumerate(dist))
        c.path([f(x, y) for x, y in zip(xs, ys, strict=True)], color=BLUE, width=1.2)
        head(c, x0 + 0.78, H - 0.13, name)
        y = 1.12
        a, b = f(first, 0)[0], f(first + STEP / z, 0)[0]
        for x in (a, b):
            c.segment((x, f(0, y - 0.02)[1]), (x, f(0, y + 0.07)[1]), width=0.8)
        c.segment((a, f(0, y + 0.03)[1]), (b, f(0, y + 0.03)[1]), width=0.8)
        say(c, b + 0.07, f(0, y + 0.03)[1], ("1", "$1/2$", "$1/3$")[k], pos="right")
    say(c, W / 2, 0.16, "$m/z$")

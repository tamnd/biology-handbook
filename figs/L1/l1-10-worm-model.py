"""L1, Chapter 10, fig:l1-10-worm-model (section 3). The two made-up rules for grouse and worms over twelve years, without
and with a treatment that halves the load each spring before the birds breed."""

from _l1_10 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure


def run(treated, years=11):
    g, load, out = 120.0, 2.0, [(0, 120.0)]
    for year in range(1, years + 1):
        if treated:
            load /= 2
        g, load = min(150.0, g * (1.5 - 0.25 * load)), load * g / 100
        out.append((year, g))
    return out


@figure("l1-10-worm-model", size=(w(0.9), 2.55), aspect="auto",
        alt="Grouse on a square kilometre for the years 0 to 11. The solid line without treatment falls from 120 to 51 in year 5 and climbs to 150 in year 10. The dashed line with half of the worms removed"
            " each spring rises to 150 in year 1 and stays there.")
def model(c):
    frame(c, (0, 11), (0, 160), "year", "grouse on a square kilometre", xticks=tuple(range(0, 12)), yticks=(0, 50, 100, 150))
    a, b = run(False), run(True)
    c.path(b, color="ink", width=1.3, dash="dashed")
    c.path(a, color="accent", width=1.5)
    for p in a:
        c.point(p, color="accent", r=1.8)
    c.text((3.3, 135), "half of the worms removed", pos="right")
    c.text((1.9, 28), "no treatment", pos="right", color="accent")

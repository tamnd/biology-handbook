"""L1, Chapter 15, fig:l1-15-pyramids. The biomass of Silver Springs (Odum, 1957) and of the sea (Bar-On and others, 2018).
The bars of each panel are to scale. Data: data/L1/energy-budgets."""

from _l1_15 import BUDGETS, CODE, ROLE, bend, rows, slab, w, words  # noqa: F401
from bhb.figlib import figure, tint

MASS = [float(r["dry_mass"]) for r in rows(BUDGETS, "spring.csv")[:4]]
SEA = (1.0, 5.0)


@figure("l1-15-pyramids", size=(w(1), 2.5), panels=2, cols=2, aspect="equal", share=False,
        alt="Two drawings side by side. Panel a, Silver Springs: four bars on top of each other, centred. The lowest, "
            "809 grams, is as wide as the panel. The next, 37, is short, the next, 11, is a small block, and the top, "
            "1.5, is a thin upright line. Panel b, the whole sea: a short green bar at the bottom for the makers, 1 "
            "gigatonne of carbon, and on it a bar five times as long for all eaters, 5 gigatonnes. An arrow beside "
            "the lower bar says that it is replaced in about a week.")
def pyramids(a, b):
    for p in (a, b):
        p.view(0, 6, 0, 4.6)
    k = 5.6 / MASS[0]
    for i, m in enumerate(MASS):
        y = 0.35 + 0.95 * i
        slab(a, 3 - k * m / 2, 3 + k * m / 2, y, y + 0.95, ROLE["PHCC"[i]], width=0.8)
        text = f"{m:.0f} g" if m >= 5 else f"{m:.1f} g"
        if i == 0:
            words(a, 3, y + 0.47, text)
        else:
            words(a, 3 + k * m / 2, y + 0.47, text, pos="right", gap=4)
    a.caption = "Silver Springs"
    k = 5.4 / SEA[1]
    slab(b, 3 - k / 2, 3 + k / 2, 0.6, 1.9, ROLE["P"], width=0.8)
    slab(b, 3 - k * 2.5, 3 + k * 2.5, 1.9, 3.2, tint("ink", 0.8), width=0.8)
    words(b, 3, 1.25, "1 Gt")
    words(b, 3, 2.55, "5 Gt: all that eat")
    b.path(bend((3.66, 0.85), (4.3, 1.2), (3.66, 1.6), 20), color="ink", width=1.0, arrow="->")
    words(b, 4.05, 1.4, "replaced in", pos="right")
    words(b, 4.05, 0.96, "about a week", pos="right")
    b.caption = "the whole sea"

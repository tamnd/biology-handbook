"""L1, Chapter 5, fig:l1-05-fast-slow. Age of the female at maturity and young in a year of the 592 mammals of
data/L1/mammal-lives (AnAge, build 15), on two axes with equal steps for equal ratios, with the least-squares line."""

import math

from _l1_05 import CODE, fit, mammals, w  # noqa: F401
from bhb.figlib import figure

NAMES = {"House mouse": ("house mouse", (150, 45), "above right"), "Little brown bat": ("little brown bat", (75, 0.42), "below"),
         "Human": ("human", (4300, 2.2), "above"), "African bush elephant": ("African elephant", (1500, 0.115), "left"),
         "Bowhead whale": ("bowhead whale", (8900, 0.72), "above"), "Red deer": ("red deer", (1900, 4.6), "above right")}


@figure("l1-05-fast-slow", size=(w(1), 3.4), aspect="auto",
        alt="A cloud of 592 grey dots, one for each species of mammal, with the age of the female at maturity"
            " from 20 days to 30 years on the axis below and the young in a year from 0.1 to 100 on the axis at"
            " the left. The cloud falls along a straight line from the house mouse at the top left to the human,"
            " the African elephant and the bowhead whale at the bottom right. The little brown bat stands under"
            " the line.")
def fast_slow(c):
    rows = mammals()
    names = {r["common_name"] for r in rows}
    miss = [n for n in NAMES if n not in names]
    if miss:
        raise SystemExit(f"not in the data: {miss}: " + str([n for n in names if "elephant" in n.lower()]))
    lx, ly = math.log10(20), math.log10(0.08)
    hx, hy = math.log10(11000), math.log10(110)
    c.view(lx - 0.33, hx + 0.12, ly - 0.52, hy + 0.32)
    c.path([(lx, ly), (hx + 0.08, ly)], color="ink", width=0.9, arrow="->")
    c.path([(lx, ly), (lx, hy + 0.08)], color="ink", width=0.9, arrow="->")
    for d, words in ((30.4, "1 month"), (365.25 / 2, "6 months"), (365.25, "1 year"), (3652.5, "10 years")):
        c.tick((math.log10(d), ly), (0, 1))
        c.text((math.log10(d), ly), "\\strut " + words, pos="below", gap=2, size="footnotesize")
    for v in (0.1, 1, 10, 100):
        c.tick((lx, math.log10(v)), (1, 0))
        c.label((lx, math.log10(v)), f"{v:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.text(((lx + hx) / 2, ly), "age of the female at maturity", pos="below", gap=17, color="mutedtext")
    c.text((lx, hy + 0.08), "young in a year", pos="above right", gap=2, color="mutedtext")
    xs = [math.log10(r["age"]) for r in rows]
    ys = [math.log10(r["young"]) for r in rows]
    for x, y in zip(xs, ys):
        c.point((x, y), color="muted", r=1.0)
    slope, height = fit(xs, ys)
    a, b = math.log10(32), math.log10(9500)
    c.path([(a, slope * a + height), (b, slope * b + height)], color="accent", width=1.7)
    for r in rows:
        if r["common_name"] in NAMES:
            word, (tx, ty), pos = NAMES[r["common_name"]]
            p, q = (math.log10(r["age"]), math.log10(r["young"])), (math.log10(tx), math.log10(ty))
            c.segment(p, q, color="ink", width=0.6)
            c.point(p, color="accent", r=2.8)
            c.text(q, "\\strut " + word, pos=pos, gap=1, size="footnotesize")

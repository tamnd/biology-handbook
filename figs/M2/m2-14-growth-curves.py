"""M2, Chapter 14, fig:m2-14-growth-curves. Three rats of Osborne and Mendel (1914), read from the printed charts."""

from _m2_14 import inch, lines
from bhb.figlib import figure

SX, SY = 0.0122, 0.0195
RATS = [
    ("rat 1530", 90, [("none", [(0, 104.6), (10.4, 87.3), (48.5, 74.2), (69, 63.6), (76.7, 63.4), (81, 57.1)])]),
    ("rat 1519", 185, [("trp", [(0, 127.8), (11, 117), (31, 106), (55, 107.4), (72.6, 102), (89.7, 101)]),
                       ("both", [(89.7, 101), (108, 118), (130, 118), (158, 149.6), (174, 148.8), (181, 141.7)])]),
    ("rat 1900", 95, [("lys", [(0, 47.6), (2.7, 49.8), (6, 44.3), (16, 44.3), (23, 40.3)]), ("trp", [(23, 40.3), (43.4, 42)]),
                      ("both", [(43.4, 42), (60.5, 79.4), (85.8, 104.7), (91.5, 118)])]),
]
STYLE = {"none": ("muted", "solid", 1.8), "trp": ("ink", "densely dashed", 1.6), "lys": ("ink", "dotted", 1.8),
         "both": ("accent", "solid", 2.0)}


@figure(
    "m2-14-growth-curves",
    size=(5.3, 3.3),
    alt=(
        "Three charts of body weight in grams against days, with the same scales. Rat 1530 had zein only and fell from 105 to 57"
        " grams in 81 days. Rat 1519 had zein with tryptophan and went from 128 to 101 grams in 90 days; then lysine was added"
        " and it rose to about 149. Rat 1900 began at 48 grams with zein and lysine and fell to 40, held 42 with zein and"
        " tryptophan, and with both amino acids rose to 118 grams at day 92."
    ))
def curves(c):
    inch(c)
    y = lambda w: SY * (w - 30)  # noqa: E731
    left = 0.0
    for k, (name, days, parts) in enumerate(RATS):
        c.path([(left, y(155)), (left, 0), (left + SX * days, 0)], color="muted", width=1.0)
        for w in range(50, 151, 25):
            c.segment((left - 0.04, y(w)), (left, y(w)), color="muted", width=0.8)
            if k == 0:
                c.label((left - 0.05, y(w)), str(w), pos="left")
        for d in range(0, days, 50):
            c.segment((left + SX * d, 0), (left + SX * d, -0.04), color="muted", width=0.8)
            c.label((left + SX * d, -0.05), str(d), pos="below")
        c.text((left + SX * days / 2, y(155) + 0.12), name)
        for food, pts in parts:
            tone, dash, wide = STYLE[food]
            c.path([(left + SX * d, y(w)) for d, w in pts], color=tone, dash=dash, width=wide)
            if food == "both":
                d, w = pts[0]
                c.arrow((left + SX * d, y(w) - (0.42 if name == "rat 1519" else 0.2)), (left + SX * d, y(w) - 0.06), color="accent", width=1.2)
        left += SX * days + 0.13
    c.text((0.1, y(47)), "zein only", pos="right", color="muted")
    x1 = SX * 90 + 0.13
    lines(c, (x1 + 0.1, y(84)), "with|tryptophan", pos="right", align="left")
    c.text((x1 + SX * 90, y(74)), "and lysine", color="accent")
    x2 = x1 + SX * 185 + 0.13
    lines(c, (x2 + 0.05, y(70)), "with|lysine", pos="right", align="left")
    c.path([(x2 + 0.17, y(59)), (x2 + 0.17, y(49))], color="muted", width=0.7)
    lines(c, (x2 + SX * 60, y(96)), "with|both", pos="left", align="right", color="accent")
    c.text((SX * 185, -0.36), "days")
    c.text((-0.38, y(155) + 0.12), "grams")

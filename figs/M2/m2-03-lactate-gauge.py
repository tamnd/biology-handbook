"""M2, Chapter 3, fig:m2-03-lactate-gauge. Lactate and pyruvate tell the ratio of free NAD; the ratio in rat liver."""

from _m2_03 import ENZ, SUGAR, card, inch, lines, log_place, square
from bhb.figlib import BACK, figure, tint


@figure("m2-03-lactate-gauge", size=(5.29, 2.3),
        alt="Left: lactate and pyruvate, which can be measured, are joined through an enzyme to NAD and NADH, which cannot."
            " Right: a dot plot on a logarithmic axis of the ratio of free NAD to NADH in rat liver. In the liquid of the"
            " cell 725 fed, 528 starved, 208 with diabetes; in the mitochondria 8, 5 and 10.")
def draw(c):
    inch(c)
    # (a) the gauge
    c.text((0.0, 1.98), "(a)", pos="right", gap=0)
    card(c, 0.0, 1.30, 2.05, 1.82, fill=tint(SUGAR, 0.88), color=SUGAR)
    c.text((1.02, 1.68), "you can measure", pos="center")
    c.text((0.52, 1.44), "lactate", pos="center", color=SUGAR)
    c.text((1.50, 1.44), "pyruvate", pos="center", color=SUGAR)
    card(c, 0.0, 0.0, 2.05, 0.52, dash="dashed")
    square(c, (0.36, 0.36), full=False)
    square(c, (1.28, 0.36), full=True)
    c.text((1.02, 0.13), "you cannot", pos="center")
    for x in (0.98, 1.07):
        ends = [(x, 0.57), (x, 1.25)]
        c.path(ends if x < 1 else ends[::-1], color="ink", width=1.1, arrow="->", layer=BACK)
    c.circle((1.025, 0.91), (0.17), fill=tint(ENZ, 0.72), color=ENZ, width=0.9)
    lines(c, (1.25, 0.91), "enzyme", pos="right", gap=1)
    # (b) the liver
    x0, x1 = 3.10, 5.10
    c.text((2.35, 1.98), "(b)", pos="right", gap=0)
    for v in (1, 10, 100, 1000):
        x = log_place(v, x0, x1, 1, 1000)
        c.path([(x, 0.34), (x, 1.52)], color="light", width=0.6, layer=BACK)
        c.path([(x, 0.34), (x, 0.29)], color="ink", width=0.8)
        c.text((x, 0.28), f"{v:,}", pos="below", gap=1)
    c.path([(x0, 0.34), (x1, 0.34)], color="ink", width=1.0)
    lines(c, ((x0 + x1) / 2, 0.06), r"\(\mathrm{NAD^{+}}\) for one NADH", pos="below", gap=0)
    for name, y, inner, outer in (("fed", 1.32, 8, 725), ("starved", 0.96, 5, 528), ("diabetes", 0.60, 10, 208)):
        c.text((x0 - 0.10, y), name, pos="left", gap=0)
        p, q = (log_place(v, x0, x1, 1, 1000) for v in (inner, outer))
        c.circle((p, y), 0.05, fill="white", color="ink", width=1.1)
        c.circle((q, y), 0.05, fill="ink", color="ink", width=1.1)
        c.text((p + 0.07, y), str(inner), pos="right", gap=1)
        side = 1 if outer == 208 else -1  # away from the line at 100
        c.text((q + 0.07 * side, y), str(outer), pos="right" if side > 0 else "left", gap=1)
    lines(c, (log_place(8, x0, x1, 1, 1000), 1.56), "mitochondria", pos="above", gap=0)
    lines(c, (log_place(480, x0, x1, 1, 1000), 1.56), "liquid of|the cell", pos="above", gap=0)

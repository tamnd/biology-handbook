"""L1, Chapter 15, fig:l1-15-energy-river. The energy of Silver Springs as a river, after Odum (1957). The widths are to
scale: 1 unit is 5,000 kcal per square metre and year. Data: data/L1/energy-budgets."""

from _l1_15 import BUDGETS, CODE, HEAT, ROLE, rows, role, w, words  # noqa: F401
from bhb.figlib import figure, tint

S = {r["part"]: r for r in rows(BUDGETS, "spring.csv")}


def band(c, pts_top, pts_low, fill, width=0.6):
    c.polygon(list(pts_top) + list(reversed(pts_low)), fill=fill, color="ink", width=width)


def ease(x0, y0, x1, y1, n=20):
    """A smooth line that leaves (x0, y0) and reaches (x1, y1) level."""
    out = []
    for k in range(n + 1):
        t = k / n
        out.append((x0 + (x1 - x0) * t, y0 + (y1 - y0) * (3 * t * t - 2 * t ** 3)))
    return out


def turn_up(x0, y0, wd, rise, n=14):
    """A band of width wd that comes in level with its low side at y0 and turns up. Gives the two sides."""
    import math
    r0, r1 = 0.35, 0.35 + wd
    cx, cy = x0, y0 + wd + r0
    low = [(cx + r1 * math.sin(math.pi / 2 * k / n), cy - r1 * math.cos(math.pi / 2 * k / n)) for k in range(n + 1)]
    top = [(cx + r0 * math.sin(math.pi / 2 * k / n), cy - r0 * math.cos(math.pi / 2 * k / n)) for k in range(n + 1)]
    return top + [(top[-1][0], rise)], low + [(low[-1][0], rise)]


@figure("l1-15-energy-river", size=(w(1), 3.5), aspect="equal",
        alt="A pale band of light enters from the left, as wide as 20,810 kilocalories. At the plants more than half "
            "of its width bends away upward as red heat, 11,977. The green band that goes on is 8,833 wide. A narrow "
            "part of it, 3,368, goes on into the plant eaters, and a large part bends down to the decomposers and to "
            "the water that leaves. At the plant eaters 1,890 bends away upward as heat, and a narrow band bends down "
            "to the decomposers. The band to the animal eaters, 383, is a thin line, and the band to the top animal "
            "eaters, 21, is thinner than a hair and is drawn as a dotted line. At the lower right the decomposers "
            "give off 4,600 as heat, and 2,500 floats away with the water.")
def energy_river(c):
    c.view(-0.1, 12.4, -0.5, 7.7)
    u = 5000.0
    light, heat_p, built = 20810 / u, 11977 / u, 8833 / u
    to_h, heat_h, to_c, rest_h = 3368 / u, 1890 / u, 383 / u, (1478 - 383) / u
    down = built - to_h                           # from the plants to the decomposers and down the river
    dec, out = 4600 / u, 2500 / u
    red, green, orange = tint(HEAT, 0.6), ROLE["P"], ROLE["H"]
    y0, xp, xh, xd, xc, end = 2.45, 1.9, 6.5, 8.6, 10.1, 11.95
    y1 = y0 + built                               # the border between heat and what is built
    yh = y1 - to_h
    band(c, [(0.0, y0 + light), (xp, y0 + light)], [(0.0, y0), (xp, y0)], tint("rna", 0.72))
    band(c, *turn_up(xp, y1, heat_p, 7.3), red)
    band(c, ease(xp, yh, xd, 0.0 + down), ease(xp, y0, xd, 0.0), green)
    band(c, [(xp, y1), (xh, y1)], [(xp, yh), (xh, yh)], green)
    band(c, *turn_up(xh, y1 - heat_h, heat_h, 7.3), red)
    band(c, ease(xh, yh + rest_h, xd, down + rest_h), ease(xh, yh, xd, down), orange)
    yc = yh + rest_h + to_c / 2
    band(c, [(xh, yc + to_c / 2), (xc, yc + to_c / 2)], [(xh, yc - to_c / 2), (xc, yc - to_c / 2)], orange, 0.4)
    c.segment((xc, yc), (end, yc), color="ink", width=1.2, dash="dotted")
    band(c, [(xd, out + dec), (end, out + dec)], [(xd, out), (end, out)], red)
    band(c, [(xd, out), (end, out)], [(xd, 0.0), (end, 0.0)], green)
    role(c, xp, y1 - 0.3, "P", 0.34)
    role(c, xh, y1 - to_h / 2, "H", 0.34)
    role(c, xc, yc, "C", 0.34)
    role(c, end, yc, "C", 0.34)
    role(c, xd, (out + dec) / 2, "D", 0.34)
    words(c, 0.8, y0 + light / 2 + 0.25, "light")
    words(c, 0.8, y0 + light / 2 - 0.25, "20,810")
    words(c, 3.15, 6.6, "heat")
    words(c, 3.15, 6.1, "11,977")
    words(c, 4.3, y1 - to_h / 2, "3,368")
    words(c, xh + 0.8, 6.6, "heat", pos="right")
    words(c, xh + 0.8, 6.1, "1,890", pos="right")
    words(c, 8.9, yc + 0.32, "383")
    words(c, 11.02, yc + 0.32, "21")
    words(c, 10.6, out + dec / 2, "heat 4,600")
    words(c, 10.6, out / 2, "2,500")

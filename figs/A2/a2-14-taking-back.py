"""A2, Chapter 14, fig:a2-14-taking-back (section 3). A cell of the first coil, and the limit of its carriers for glucose.

Filtration 125 mL a minute, first loss near 200 mg in 100 mL, top 375 mg a minute (ref openstaxreabsorption). The bend of the curve is drawn by hand through these values."""

import numpy as np
from _a2_14 import CELL, FLUID, NUC, SALT, SUGAR, WALL, WATER, box, oval, say, w

from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.30


def taken(c):
    """The amount taken back in mg a minute at the plasma value c in mg for 100 mL: the filtered line up to 200, then a bend to the top of 375."""
    c = np.asarray(c, float)
    u = np.clip((c - 200) / 250, 0, 1)
    # a cubic that leaves the line with its slope and reaches the top without a corner
    h00, h10, h01 = 2 * u**3 - 3 * u**2 + 1, u**3 - 2 * u**2 + u, -2 * u**3 + 3 * u**2
    return np.where(c <= 200, 1.25 * c, h00 * 250 + h10 * 250 * 1.25 + h01 * 375)


assert abs(float(taken(200)) - 250) < 1e-9 and abs(float(taken(450)) - 375) < 1e-9


@figure("a2-14-taking-back", size=(W, H), aspect="equal",
        alt="Panel a: one cell of the first coil between the fluid of the tube on the left and the blood on the right. On the left face a carrier lets a sodium ion and a glucose in together. On the right face a pump sends sodium out to the blood, and a second carrier lets glucose out. "
            "Dashed arrows show water that follows. Panel b: a graph of glucose in milligrams for each minute against glucose in plasma in milligrams for each 100 millilitres. The filtered amount is a straight line. The amount taken back follows it up to 200 and then bends to a flat top at 375. "
            "The gap between the two lines is the amount in the urine.")
def back(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right", gap=0)
    x0, x1, y0, y1 = 0.62, 1.86, 0.30, 2.86
    box(c, 0.02, y0, x0 + 0.12, y1, FLUID, None)
    box(c, x1, y0, 2.44, y1, "#EFC4BD", None)
    for a, b in ((y1 - 0.02, y1), (y0, y0 + 0.02)):
        box(c, x0, a, x1, b, "white", None)
    # the cell with its brush of folds towards the tube
    n, brush = 22, []
    step = (y1 - y0 - 0.06) / n
    for k in range(n):
        top = y1 - 0.03 - step * k
        brush += [(x0 + 0.12, top - 0.12 * step), (x0 + 0.035, top - 0.14 * step), (x0 + 0.012, top - 0.28 * step), (x0 + 0.012, top - 0.48 * step), (x0 + 0.035, top - 0.62 * step), (x0 + 0.12, top - 0.64 * step)]
    c.polygon([(x0 + 0.12, y1 - 0.03), *brush, (x0 + 0.12, y0 + 0.03), (x1, y0 + 0.03), (x1, y1 - 0.03)], fill=CELL, color=WALL, width=1.0)
    c.polygon(oval(1.22, 0.62, 0.20, 0.15), fill=NUC, color="dna", width=0.8)
    # the carrier for sodium and glucose
    y = 2.36
    c.rounded_rect(x0 - 0.05, y - 0.17, x0 + 0.21, y + 0.17, 0.06, fill="#BFD8C8", color="ink", width=0.9)
    c.arrow((0.20, y + 0.08), (1.02, y + 0.08), color=SALT, width=1.6)
    c.arrow((0.20, y - 0.08), (1.02, y - 0.08), color=SUGAR, width=1.6)
    say(c, 0.04, y + 0.24, "Na$^+$", pos="right", gap=0)
    say(c, 0.04, y - 0.24, "glucose", pos="right", gap=0)
    say(c, 0.92, y - 0.26, "SGLT2", pos="right", gap=0)
    # the pump
    y = 2.44
    c.circle((x1, y), 0.17, fill="#E4C9E6", color="ink", width=0.9)
    c.arrow((x1 - 0.42, y), (x1 + 0.40, y), color=SALT, width=2.2)
    say(c, x1 - 0.22, y + 0.26, "pump")
    say(c, 2.42, y + 0.24, "Na$^+$", pos="left", gap=0)
    # glucose leaves
    y = 1.66
    c.rounded_rect(x1 - 0.13, y - 0.12, x1 + 0.13, y + 0.12, 0.05, fill="#BFD8C8", color="ink", width=0.9)
    c.arrow((x1 - 0.46, y), (x1 + 0.40, y), color=SUGAR, width=1.6)
    say(c, 2.42, y - 0.22, "glucose", pos="left", gap=0)
    # water
    y = 1.14
    c.path([(0.20, y), (2.26, y)], color=WATER, width=2.0, dash="dashed", arrow="->")
    say(c, 1.24, y + 0.16, "water follows")
    say(c, 0.31, 0.14, "tube")
    say(c, (x0 + x1) / 2, 0.14, "cell")
    say(c, 2.15, 0.14, "blood")
    # the graph
    say(c, 2.72, H - 0.12, "(b)", pos="right", gap=0)
    g = ph.Frame(c, (0, 600), (0, 750), box=(3.18, 0.62, W - 0.12, 2.70))
    for v in (0, 250, 500, 750):
        c.segment(g(0, v), g(600, v), color="light", width=0.6)
        c.text(tuple(g(0, v) - (0.07, 0)), str(v), pos="left", gap=0)
    for v in (0, 200, 400, 600):
        c.segment(g(v, 0), g(v, 0) - (0, 0.05), color="ink", width=0.8)
        c.text(tuple(g(v, 0) - (0, 0.17)), str(v), pos="center")
    xs = np.linspace(0, 600, 121)
    up, lo = np.stack([xs, 1.25 * xs], axis=1), np.stack([xs, taken(xs)], axis=1)
    c.polygon([tuple(g(*p)) for p in np.vstack([up[40:], lo[40:][::-1]])], fill="#F0D456", color=None)
    c.path([tuple(g(*p)) for p in up], color="ink", width=1.4, dash="dashed")
    c.path([tuple(g(*p)) for p in lo], color=SUGAR, width=2.2)
    c.path([g(0, 750), g(0, 0), g(600, 0)], color="ink", width=1.0)
    say(c, *g(330, 640), "filtered")
    say(c, *g(430, 290), "taken back")
    say(c, *g(512, 470), "urine")
    say(c, 2.80, 2.90, "glucose (mg in a minute)", pos="right", gap=0)
    say(c, (3.18 + W - 0.12) / 2, 0.14, "in plasma (mg in 100 mL)")

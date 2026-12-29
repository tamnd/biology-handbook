"""M2, Chapter 8, fig:m2-08-spots. The places of the spots after 5 and after 90 seconds, after Benson and co-workers (1950).
The places are read from the published chart, as the way of a substance in percent of the way of the liquid."""

from _m2_08 import GREY, inch, lines
from bhb.figlib import figure

S = 0.0284  # inches for one percent
W, H = 62 * S, 53 * S
# name: percent in phenol (to the left), percent in butanol with propionic acid (upward), radius in inches
SPOT = {"PGA": (9, 9, 0.075), "HMP": (7, 4.4, 0.06), "triose": (16, 11, 0.05), "PEP": (11, 17, 0.05), "sucrose": (40, 15, 0.085),
        "aspartic": (16, 23, 0.07), "malic": (17, 45, 0.085), "alanine": (55, 33, 0.085)}


def sheet(c, x0, names, faint=()):
    c.polygon([(x0, 0), (x0 + W, 0), (x0 + W, H), (x0, H)], fill="#FBF8EF", width=1.1)
    ox, oy = x0 + W - 0.02, 0.02
    c.path([(ox - 0.06, oy + 0.045), (ox - 0.0, oy + 0.045)], width=0.9)
    c.path([(ox - 0.03, oy + 0.015), (ox - 0.03, oy + 0.075)], width=0.9)
    at = {}
    for n in names:
        a, b, r = SPOT[n]
        p = at[n] = (ox - a * S, oy + b * S)
        c.circle(p, r, n=36, fill=GREY if n in faint else "ink", color="ink", width=0.4, layer=5)
    c.arrow((ox - 0.1, -0.11), (x0 + 0.1, -0.11), color="muted", width=1.1)
    c.text((x0 + W / 2, -0.27), "first liquid")
    return at, x0 + W


def words(c, right, y, say, p):
    lines(c, (right + 0.09, y), say, pos="right", align="left")
    c.path([(right + 0.09, y), (p[0] + 0.05, p[1])], color="muted", width=0.8, layer=6)


@figure(
    "m2-08-spots",
    size=(5.35, 2.65),
    panels=2,
    alt=(
        "Two sheets of the same size with the starting point at the lower right corner. An arrow below each sheet shows the first"
        " liquid running to the left. On the first sheet, 5 seconds, there is one dark spot, near the starting point, marked"
        " 3-phosphoglycerate. On the second sheet, 90 seconds, this spot is there with seven more: sugar phosphates, triose"
        " phosphate and phosphoenolpyruvate near it, then aspartic acid, malic acid, sucrose and alanine further away."
    ))
def spots(c1, c2):
    for c in (c1, c2):
        inch(c)
    c1.caption = "after 5 seconds"
    at, r = sheet(c1, 0, ["PGA"])
    words(c1, r, 0.42, "3-phospho-|glycerate", at["PGA"])
    c2.caption = "after 90 seconds"
    at, r = sheet(c2, 0, list(SPOT))
    words(c2, r, 0.42, "3-phospho-|glycerate", at["PGA"])
    lines(c2, (r + 0.09, 0.0), "sugar|phosphates", pos="right", align="left")
    c2.path([(r + 0.09, 0.11), (at["HMP"][0] + 0.05, at["HMP"][1])], color="muted", width=0.8, layer=6)
    lines(c2, (at["triose"][0] - 0.05, at["triose"][1]), "triose|phosphate", pos="left")
    words(c2, r, 0.85, "phosphoenol-|pyruvate", at["PEP"])
    c2.text((at["aspartic"][0] - 0.06, at["aspartic"][1] + 0.0), "aspartic acid", pos="left")
    c2.text((at["malic"][0] - 0.08, at["malic"][1]), "malic acid", pos="left")
    c2.text((at["sucrose"][0] - 0.07, at["sucrose"][1]), "sucrose", pos="left")
    c2.text((at["alanine"][0] + 0.08, at["alanine"][1]), "alanine", pos="right")

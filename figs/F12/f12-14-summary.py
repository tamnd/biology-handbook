"""F12, Chapter 14, fig:f12-14-summary (summary.md). A memory and a tablet, a fair test, and the many around the few."""

from _f12_14 import GREY, RED, SHADE, around, body, box, cell, coin, dots, everywhere, germ, head, leaflet, lens, put, say, vial, w
from bhb.figlib import figure

W, H = w(1), 2.25
A, B = 1.78, 3.50


@figure("f12-14-summary", size=(W, H), aspect="equal",
        alt="Three panels. In the body: a germ with triangles beside a memory cell with a notch that fits, and a body with dots all over. "
            "The test: a coin above two bottles that look the same, and two bars. With everybody: a ring of people round a pram, and a leaflet with a magnifying glass.")
def summary(c):
    c.view(0, W, 0, H)
    for x in (A, B):
        c.segment((x, 0.04), (x, H - 0.06), color="light", width=0.8)
    for a, b, words in ((0, A, "In the body"), (A, B, "The test"), (B, W, "With everybody")):
        head(c, (a + b) / 2, H - 0.13, words)
    germ(c, 0.26, 1.60, 0.155, fill=SHADE, color="accent")
    cell(c, 0.62, 1.60, 0.165, "tri", 180, fill=SHADE)
    say(c, 0.44, 1.23, "it remembers")
    q = body(c, 1.27, 0.62, 0.86)
    dots(c, everywhere(q, 44, "small", 0.08), 0.015)
    say(c, 0.88, 0.34, "a tablet goes")
    say(c, 0.88, 0.15, "everywhere")
    m = (A + B) / 2
    coin(c, m, 1.66, 0.19)
    for k in (-1, 1):
        c.arrow((m + 0.22 * k, 1.56), (m + 0.42 * k, 1.40), color="ink", width=1.3)
        vial(c, m + 0.50 * k, 0.86, 0.50)
    for x, v, fill in ((m - 0.13, 28, GREY), (m + 0.13, 71, RED)):
        c.polygon(box(x - 0.09, 0.62, x + 0.09, 0.62 + 0.0082 * v), fill=fill, color="ink", width=0.8)
    c.segment((m - 0.30, 0.62), (m + 0.30, 0.62), color="ink", width=0.9)
    say(c, m, 0.34, "lots, a secret,")
    say(c, m, 0.15, "a count at the end")
    m = (B + W) / 2
    around(c, m, 1.50, 0.70, 0.27, 0.23, 0.42, -0.24)
    leaflet(c, put(m - 0.34, 0.55, 0.56), lines=7)
    lens(c, m + 0.16, 0.84, 0.15)
    c.circle((m + 0.16, 0.84), 0.035, fill="accent", color=None)
    say(c, m, 0.34, "many protect a few,")
    say(c, m, 0.15, "many find a rare harm")

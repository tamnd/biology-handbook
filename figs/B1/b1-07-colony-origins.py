"""B1, Chapter 7, fig:b1-07-colony-origins (section 2). What lands on a plate, and what is seen some days later."""

from _b1_07 import FAINT, GREY, PALE, cell, chain, head, oval, rod, say, w
from bhb.figlib import figure

W, H = w(1), 2.72
XS = [0.54 + 1.053 * k for k in range(5)]
CLUMP = [(-0.26, 0.10, 60), (-0.18, 0.22, 25), (-0.02, 0.27, -5), (0.15, 0.23, -30), (0.27, 0.10, -70), (0.27, -0.08, 80), (0.17, -0.20, 35), (0.01, -0.25, 5),
         (-0.16, -0.21, -30), (-0.27, -0.07, -75), (-0.05, 0.10, 30), (0.08, -0.06, -40)]


@figure("b1-07-colony-origins", size=(W, H), aspect="equal",
        alt="Five columns with an upper and a lower picture each. Upper row, what lands: one rod; a chain of four rods; a clump of many rods on a grain; a "
            "torn dead rod; a whole rod that does not divide here. Lower row, what you see after some days: one colony, one colony, one colony, nothing, "
            "nothing. The words under the pictures count 1, 4, 12, 1 and 1 cells in the upper row and 1, 1, 1, 0 and 0 colonies in the lower row.")
def colony_origins(c):
    c.view(0, W, 0, H)
    top, low = 1.94, 0.62
    head(c, 0.02, H - 0.10, "What lands", pos="right")
    head(c, 0.02, 1.20, "Some days later", pos="right")
    for x in XS:
        c.rounded_rect(x - 0.49, top - 0.36, x + 0.49, top + 0.50, 0.05, color="muted", width=0.7, fill=FAINT)
        c.rounded_rect(x - 0.49, low - 0.36, x + 0.49, low + 0.44, 0.05, color="muted", width=0.7, fill=FAINT)
    y = top + 0.07
    cell(c, XS[0], y, 0.30, 0.13, 20, fill="accent")
    chain(c, XS[1], y, 4, 0.20, 0.12, 12, fill="accent")
    c.polygon(oval(XS[2], y, 0.24, 0.20), fill=PALE, color="muted", width=0.8)
    for px, py, a in CLUMP:
        cell(c, XS[2] + px, y + py, 0.17, 0.08, a, fill="accent", width=0.5)
    c.polygon(rod(XS[3], y, 0.34, 0.15, 15), fill="white", color=GREY, width=0.9)
    c.polygon([(XS[3] + 0.02, y + 0.12), (XS[3] + 0.07, y - 0.02), (XS[3] + 0.14, y + 0.14)], fill=FAINT, color=None)
    for px, py in ((0.09, 0.02), (0.13, 0.14), (0.20, 0.20), (0.08, 0.20), (0.24, 0.10)):
        c.circle((XS[3] + px, y + py), 0.012, fill=GREY, color=None)
    cell(c, XS[4], y, 0.30, 0.13, -15, fill="white", width=1.0)
    c.polygon(rod(XS[4], y, 0.17, 0.05, -15), fill="accent", color=None)
    for x, words in zip(XS, ("1 cell", "4 cells", "12 cells", "1 dead cell", "1 at rest"), strict=True):
        say(c, x, top - 0.49, words)
    for x in XS[:3]:
        c.circle((x, low + 0.04), 0.21, fill="accent", color="ink", width=0.8)
    for x, words in zip(XS, ("1 colony", "1 colony", "1 colony", "nothing", "nothing"), strict=True):
        say(c, x, low - 0.49, words)


assert len(CLUMP) == 12 and 1 + 4 + len(CLUMP) + 1 + 1 == 19

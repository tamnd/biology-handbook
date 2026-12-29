"""B1, Chapter 8, fig:b1-08-filter-scale (section 3). Cells and viruses above gaps of 0.22 micrometres, all at one scale."""

import math

from _b1_08 import GREY, MIDDLE, PALE, SHADE, cell, lead, oval, rod, say, sheet, w
from bhb.figlib import figure

W, H = w(1), 3.3
S = 0.92  # inches for one micrometre


def virus(c, x, y):
    r = 0.0898 / 2 * S
    c.circle((x, y), r, fill="accent", color="ink", width=0.5)
    for k in range(10):
        a = 2 * math.pi * k / 10
        c.segment((x + r * math.cos(a), y + r * math.sin(a)), (x + 1.4 * r * math.cos(a), y + 1.4 * r * math.sin(a)), color="ink", width=0.7)


def stick(c, x, y, angle):
    c.polygon(rod(x, y, 0.30 * S, 0.018 * S, angle), fill="ink", color="ink", width=0.4)


@figure("b1-08-filter-scale", size=(W, H), aspect="equal",
        alt="A drawing at one scale with a bar of one micrometre. At the foot lies a sheet cut across, with gaps of 0.22 micrometres. On it lie a large rod of E. coli, an oval spore and a small rod of Brevundimonas, all wider than the gaps. A small ball with spikes, a coronavirus, and a thin stick, a tobacco virus, are narrower than the gaps, and one of each lies inside a gap.")
def scale(c):
    c.view(0, W, 0, H)
    top, thick = 1.0, 0.62
    mids = sheet(c, 0.02, W - 0.02, top, thick, 0.22 * S, 1.05, fill=PALE, start=0.62)
    c.polygon(rod(1.62, top + 0.70, 3.0 * S, 1.3 * S, 0, n=60), fill=SHADE, color="ink", width=1.3)
    say(c, 1.62, top + 0.70, r"\textit{E. coli}")
    x = 3.75
    c.polygon(oval(x, top + 0.36, 0.6 * S, 0.3 * S, n=90), fill="white", color="ink", width=2.0)
    c.polygon(oval(x, top + 0.36, 0.33 * S, 0.14 * S, n=60), fill=MIDDLE, color=None)
    say(c, x, top + 0.80, "spore")
    x = 4.80
    cell(c, x, top + 0.17, 0.8 * S, 0.3 * S, 0, fill=GREY, width=1.0)
    say(c, 5.27, top + 0.45, r"\textit{Brevundimonas}", pos="left")
    virus(c, mids[2], top - 0.26)
    stick(c, mids[3], top - 0.30, 84)
    virus(c, 3.30, 2.62)
    stick(c, 4.22, 2.62, 25)
    say(c, 3.30, 2.87, "coronavirus")
    say(c, 4.52, 2.87, "tobacco virus")
    stick(c, 4.55, 2.62, -20)
    lead(c, (mids[1], 0.36), (mids[1], 0.26))
    say(c, mids[1], 0.14, r"gap 0.22\,\textmu m")
    c.segment((0.25, 2.92), (0.25 + S, 2.92), color="ink", width=2.4)
    say(c, 0.25 + S / 2, 3.10, r"1\,\textmu m")

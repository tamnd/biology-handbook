"""C1, Chapter 2, fig:opening-plate. Cells from a bacterium to a frog egg, in three frames, each ten times coarser
than the one above. Every frame is drawn to its own scale bar.

The mouse and elephant red cells keep the shape of the human red cell (width 7.5 micrometres at a volume of 99) and
take their width from their volume: mouse 6.0, elephant 8.0 micrometres.
"""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, DNA, LIVING, MEMBRANE, STORE  # noqa: F401

FW, FH = 84.0, 16.5
RED = tint("energy", 0.5)
PALE = tint("energy", 0.82)


def rod(c, at, length, w):
    c.rounded_rect(at[0] - length / 2, at[1] - w / 2, at[0] + length / 2, at[1] + w / 2, w / 2,
                   color="ink", width=0.7, fill=tint(LIVING, 0.6))


def ball(c, at, r, nucleus=False, bud=False):
    c.circle(at, r, color="ink", width=0.7, fill=tint(LIVING, 0.6))
    if nucleus:
        c.circle((at[0] + 0.25 * r, at[1]), 0.4 * r, color="ink", width=0.5, fill=tint(DNA, 0.5))
    if bud:
        c.path([(at[0] - r, at[1] - 0.3 * r), (at[0] - r + 0.4, at[1] - 0.3 * r)], color="ink", width=1.0)


def disc(c, at, d):
    c.circle(at, d / 2, color="ink", width=0.6, fill=RED)
    c.circle(at, 0.5 * (d / 2), color=None, fill=PALE)


def egg(c, at, r, coat=False):
    c.circle(at, r, color="ink", width=0.7, fill=tint(STORE, 0.75))
    if coat:
        c.circle(at, r * 1.18, color="muted", width=0.6, dash="dashed")


def frog(c, at, r):
    c.circle(at, r, color="ink", width=0.8, fill=PALE)
    cap = [(at[0] + r * np.cos(a), at[1] + r * np.sin(a)) for a in np.linspace(0, np.pi, 30)]
    c.polygon(cap, color=None, fill=tint("ink", 0.5), opacity=0.8)
    c.circle(at, r, color="ink", width=0.8)


def box_cell(c, at, long, tall):
    x, y = at
    c.rounded_rect(x - long / 2, y - tall / 2, x + long / 2, y + tall / 2, 0.8, color="ink", width=0.7,
                   fill=tint(MEMBRANE, 0.45))
    c.rounded_rect(x - long / 2 + 0.6, y - tall / 2 + 0.6, x + long / 2 - 0.6, y + tall / 2 - 0.6, 0.6,
                   color=MEMBRANE, width=0.4, fill=tint(STORE, 0.86))
    c.circle((x - long / 2 + 3, y), 1.2, color="ink", width=0.4, fill=tint(DNA, 0.5))


def flat(c, at, w, nucleus):
    c.circle(at, w / 2, color="muted", width=0.6, fill=PALE)
    c.circle(at, nucleus / 2, color="ink", width=0.5, fill=tint(DNA, 0.45))


def frame(c, y0, bar_text):
    c.rounded_rect(0, y0, FW, y0 + FH, 0.4, color="muted", width=1.0, fill="white")
    bio.scale_bar(c, (3, y0 + 2), 10, text=bar_text)       # ten units, each frame to its own scale


def name(c, at, below, text):
    c.text((at[0], at[1] - below), text, pos="center", size="scriptsize")


@figure("c1-02-opening-plate", size=(FULL, 3.5), aspect="equal",
        alt="Three frames, one below the other, each at a scale ten times coarser than the last. The first frame "
            "holds a bacterium, a yeast cell, three red blood cells and a cancer cell. The second holds a cheek "
            "cell, a human egg and a long onion cell, with the cancer cell now a dot. The third holds a frog egg "
            "cell as large as a coin, with the human egg as a dot.")
def opening_plate(c):
    # frame 1, one unit is one micrometre, scale bar 10 um
    y = 35.0
    frame(c, y, r"10 µm")
    m = y + 8.5
    rod(c, (14, m), 3.9, 1.3); name(c, (14, m), 4, "bacterium")
    ball(c, (24, m), 2.5, bud=True); name(c, (24, m), 4, "yeast")
    disc(c, (34, m), 6.0); disc(c, (41, m), 7.5); disc(c, (49, m), 8.0)
    name(c, (41, m), 6, "red cells")
    ball(c, (68, m), 6.95, nucleus=True); name(c, (68, m), 9, "cancer cell")
    # frame 2, one unit is ten micrometres, scale bar 100 um
    y = 17.5
    frame(c, y, r"100 µm")
    m = y + 8.5
    flat(c, (14, m), 7.1, 1.2); name(c, (14, m), 5, "cheek cell")
    ball(c, (25, m - 2), 0.7, nucleus=False); name(c, (25, m - 2), 2, "cancer cell")
    egg(c, (38, m), 6.0, coat=True); name(c, (38, m), 9, "human egg")
    box_cell(c, (62, m), 30, 7.5); name(c, (62, m), 6, "onion cell")
    # frame 3, one unit is a hundred micrometres, scale bar 1 mm
    y = 0.0
    frame(c, y, r"1 mm")
    m = y + 8.5
    frog(c, (22, m), 6.25); name(c, (22, m), 8, "frog egg")
    egg(c, (40, m), 0.6); name(c, (40, m), 2.4, "human egg")

"""C1, Chapter 2, fig:opening-plate. Cells from a bacterium to a frog egg, in three frames, each ten times coarser
than the one above. Every frame is drawn to its own scale bar.

The mouse and elephant red cells keep the shape of the human red cell (width 7.5 micrometres at a volume of 99) and
take their width from their volume: mouse 6.0, elephant 8.0 micrometres.
"""

import numpy as np

from _c1_kit import lines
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
    bio.scale_bar(c, (2.5, y0 + 4.6), 10, text=bar_text)        # ten units, each frame to its own scale


def name(c, at, words, pos="center"):
    lines(c, at, words, pos=pos, size="footnotesize", align="left" if pos == "right" else "center")


@figure("c1-02-opening-plate", size=(FULL, 3.5), aspect="equal",
        alt="Three frames, one below the other, each at a scale ten times coarser than the last. The first frame "
            "holds a bacterium, a yeast cell, three red blood cells and a cancer cell. The second holds a cheek "
            "cell, a human egg and a long onion cell, with the cancer cell now a dot. The third holds a frog egg "
            "cell as large as a coin, with the human egg as a dot.")
def opening_plate(c):
    # frame 1, one unit is one micrometre, scale bar 10 um
    y = 35.0
    frame(c, y, r"10 µm")
    m, low = y + 9.6, y + 2.6
    rod(c, (21, m), 3.9, 1.3); name(c, (21, low), "bacterium")
    ball(c, (31.5, m), 2.5, bud=True); name(c, (31.5, low), "yeast")
    disc(c, (40, m), 6.0); disc(c, (47.5, m), 7.5); disc(c, (56, m), 8.0)
    name(c, (47.5, low), "red cells")
    ball(c, (69, y + 8.25), 6.95, nucleus=True); name(c, (76.3, y + 8.25), "cancer\\\\cell", pos="right")
    # frame 2, one unit is ten micrometres, scale bar 100 um
    y = 17.5
    frame(c, y, r"100 µm")
    m, low = y + 9.6, y + 2.6
    flat(c, (19, m), 7.1, 1.2); name(c, (19, low), "cheek cell")
    ball(c, (28.5, m), 0.7, nucleus=False); name(c, (28.5, low + 1.2), "cancer\\\\cell")
    egg(c, (39.5, y + 8.25), 6.0, coat=True); name(c, (46.2, low), "human egg", pos="right")
    box_cell(c, (66.5, m), 30, 7.5); name(c, (68, low), "onion cell")
    # frame 3, one unit is a hundred micrometres, scale bar 1 mm
    y = 0.0
    frame(c, y, r"1 mm")
    m, low = y + 9.6, y + 2.6
    frog(c, (26, y + 8.25), 6.25); name(c, (33, y + 8.25), "frog egg", pos="right")
    egg(c, (54, m), 0.6); name(c, (54, low), "human egg")

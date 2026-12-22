"""C1, Chapter 13, fig:chapter-map. The path through the chapter drawn as a loop, because the cell cycle is a loop.
An entry box leads in; five stops run clockwise around the loop and the last returns to the first; the lab hangs below
on a short stalk. A map, not to scale."""

import numpy as np

from bhb.figlib import figure

from _c1_13 import FOLLOW

CODE = "C1"

O = (7.5, 3.95)   # the centre of the loop
R = 2.5           # the radius of the loop
HH = 0.4          # the half height of a stop box

# The five stops on the loop, number and title, at angles clockwise from the top.
LOOP = (
    (2, "the cell cycle", 90),
    (3, "stages of mitosis", 18),
    (4, "the spindle", -54),
    (5, "the checkpoints", -126),
    (6, "two cells from one", 162),
)


def at(deg):
    return (O[0] + R * np.cos(np.radians(deg)), O[1] + R * np.sin(np.radians(deg)))


def box(c, cen, num, title, half=1.12):
    c.rounded_rect(cen[0] - half, cen[1] - HH, cen[0] + half, cen[1] + HH, 0.18, color="ink", width=1.1, fill="white")
    c.text(cen, title, pos="center", color="ink", math=False, size="footnotesize")
    c.label((cen[0] - half + 0.06, cen[1] + HH - 0.04), str(num), pos="above right", color=FOLLOW, size="footnotesize")


def arc_arrow(c, a0, a1):
    aa = np.linspace(a0, a1, 16)
    rr = R - 0.78
    c.path([(O[0] + rr * np.cos(np.radians(t)), O[1] + rr * np.sin(np.radians(t))) for t in aa],
           color="muted", width=1.0, arrow="->")


@figure("c1-13-chapter-map", size=(4.77, 3.1),
        alt="A map of the chapter drawn as a loop, because the cell cycle is a loop. An entry box, section 1 a full "
            "set for each, leads in at the top left. Five stops run clockwise around the loop: the cell cycle 2, "
            "stages of mitosis 3, the spindle 4, the checkpoints 5, and two cells from one 6, which returns to the "
            "first. The lab, section 7 measure it in a root tip, hangs below the loop on a short stalk.")
def chapter_map(c):
    c.circle(O, R, color="muted", width=0.9, fill=None)

    # the five stops and the clockwise arrows between them
    for num, title, deg in LOOP:
        box(c, at(deg), num, title)
    degs = [deg for _, _, deg in LOOP]
    for a, b in zip(degs, degs[1:] + degs[:1]):
        step = (b - a) % 360
        arc_arrow(c, a - 0.18 * step, a - 0.82 * step)

    # the entry box leads into the first stop
    entry = (2.2, 6.9)
    box(c, entry, 1, "a full set for each", half=1.3)
    c.arrow((entry[0] + 1.3, entry[1] - 0.2), (at(90)[0] - 1.12, at(90)[1] + 0.2), color="muted", width=1.0)

    # the lab hangs below the loop on a short stalk
    c.segment((O[0], O[1] - R), (O[0], 0.95), color="muted", width=1.0)
    box(c, (O[0], 0.5), 7, "measure in a root tip", half=1.45)

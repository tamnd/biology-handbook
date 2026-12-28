"""C1, Chapter 6, fig:tonicity-plant. A plant cell in the same three waters. The wall takes the strain: the cell goes turgid, not burst, in hypotonic water, is flaccid when matched, and plasmolyses in hypertonic water, the living part pulling from the wall. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint
from _c1_06 import MEMBRANE, WATER, ball, crooked, membrane, water


CODE = "C1"

WALL = "wall"        # the stiff cell wall, the olive of Chapter 5


def box(c, half=2.4):
    """The stiff cell wall, a thick square box that keeps its shape in every case."""
    c.rounded_rect(-half, -half, half, half, 0.2, fill=None, color=WALL, width=3.0)


def contents(c, hx, hy, inset):
    """The living part inside the wall: a membrane bag filled with watery sap. inset is the gap to the wall."""
    x, y = hx - inset, hy - inset
    c.rounded_rect(-x, -y, x, y, 0.45 if inset > 0.5 else 0.25,
                   fill=tint(WATER, 0.5), color=MEMBRANE, width=1.4)


PANELS = 3


@figure("c1-06-tonicity-plant", size=(4.77, 1.85), panels=3,
        alt="Three plant cells in a row, each a box with a thick olive wall. Left, turgid: the membrane and sap press against the wall, water arrows in. Middle, flaccid: the membrane just meets the wall. Right, plasmolysed: the membrane and sap have shrunk into a ball in the middle, a clear gap to the wall marked in the accent, water arrows out.")
def tonicity_plant(turgid, flaccid, plasmo):
    for c in (turgid, flaccid, plasmo):
        c.view(-3.7, 3.9, -2.6, 2.6)
    # Turgid: water in, the sap presses out against the wall, which holds; it does not burst.
    box(turgid)
    contents(turgid, 2.25, 2.25, 0.0)
    for y in (1.2, 0.0, -1.2):
        crooked(turgid, (-3.6, y), (-2.0, y), color=WATER, amp=0.12, waves=3, width=1.0)
    turgid.caption = "turgid: firm on the wall"
    # Flaccid: matched, the membrane just touches the wall, a little slack.
    box(flaccid)
    contents(flaccid, 2.2, 2.2, 0.0)
    flaccid.caption = "flaccid: just touching"
    # Plasmolysed: water out, the living part pulls from the wall; the gap is the key, in the accent.
    box(plasmo)
    plasmo.circle((0, 0), 1.35, fill=tint(WATER, 0.5), color=MEMBRANE, width=1.4)
    plasmo.segment((1.5, 1.5), (2.75, 1.5), color="accent", width=0.9)
    plasmo.point((1.5, 1.5), color="accent", r=1.3)
    plasmo.text((2.75, 1.5), "gap", pos="right", gap=1.5, color="accent")
    for y in (0.8, 0.0, -0.8):
        x = -(1.35**2 - y * y) ** 0.5 - 0.12
        crooked(plasmo, (x, y), (-3.6, y), color=WATER, amp=0.12, waves=3, width=1.0)
    plasmo.caption = "plasmolysed: pulls away"

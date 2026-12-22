"""C1, Chapter 11, fig:plant-wall. Two plant cells, their walls pierced by living channels that join the insides,
with the glue of the middle lamella between the walls. One channel is drawn large. A drawing of our own, not to
scale.

Size limit about 1 kDa [alberts2023]."""

from _c1_11 import MATRIX, MEMBRANE, PORE, SMALL, small_molecule

from bhb.figlib import figure, tint
from bhb.figlib.bio import not_to_scale

CODE = "C1"


@figure("c1-11-plant-wall", size=(4.45, 3.0), aspect="equal",
        alt="Two plant cells side by side, each with a thick wall. Between the two walls is a thin shared layer, the "
            "middle lamella, marked as the glue. Several narrow channels cross both walls and join the insides. One "
            "channel is drawn large below: the plasma membrane runs through it unbroken, with a thin tube of "
            "endoplasmic reticulum down its centre and a narrow sleeve around it.")
def plant_wall(c):
    top, bot = 6.0, 26.0
    # the two cell insides
    c.polygon([(-30, top), (-6, top), (-6, bot), (-30, bot)], fill=tint(MEMBRANE, 0.72), color=MEMBRANE, width=1.2)
    c.polygon([(6, top), (30, top), (30, bot), (6, bot)], fill=tint(MEMBRANE, 0.72), color=MEMBRANE, width=1.2)
    c.text((-18, 21.0), r"\text{cell}", pos="center", color="mutedtext")
    c.text((18, 21.0), r"\text{cell}", pos="center", color="mutedtext")
    # the two thick walls and the middle lamella between them
    c.polygon([(-6, top), (-2, top), (-2, bot), (-6, bot)], fill=tint(MATRIX, 0.6), color=MATRIX, width=0.8)
    c.polygon([(2, top), (6, top), (6, bot), (2, bot)], fill=tint(MATRIX, 0.6), color=MATRIX, width=0.8)
    c.polygon([(-2, top), (2, top), (2, bot), (-2, bot)], fill=tint("accent", 0.5), color="accent", width=0.8)
    c.text((0, bot + 1.2), r"\text{middle lamella (glue)}", pos="above", color="accent")
    c.text((-18, bot + 1.2), r"\text{wall}", pos="above", color=MATRIX)
    # several narrow channels crossing both walls
    for y in (10.0, 15.0, 22.0):
        c.rounded_rect(-6, y - 0.7, 6, y + 0.7, 0.3, fill=tint(PORE, 0.5), color=PORE, width=0.8)
    c.segment((-13.5, 15.0), (-6.2, 15.0), color=PORE, width=0.7)
    c.text((-14.0, 15.0), r"\text{channels}", pos="left", color=PORE)
    # one channel drawn large below
    bx, by = 0.0, -4.0
    c.text((bx, by + 5.0), r"\text{one channel}", pos="above", color="ink")
    c.rounded_rect(bx - 14, by - 3.2, bx + 14, by + 3.2, 1.0, fill=tint(MATRIX, 0.6), color=MATRIX, width=0.8)  # wall
    c.segment((bx - 14, by + 2.0), (bx + 14, by + 2.0), color=MEMBRANE, width=1.4)   # plasma membrane, unbroken
    c.segment((bx - 14, by - 2.0), (bx + 14, by - 2.0), color=MEMBRANE, width=1.4)
    c.text((bx - 14, by + 3.4), r"\text{plasma membrane}", pos="right", color=MEMBRANE)
    c.segment((bx - 14, by + 0.4), (bx + 14, by + 0.4), color="energy", width=1.0)   # the ER tube
    c.segment((bx - 14, by - 0.4), (bx + 14, by - 0.4), color="energy", width=1.0)
    c.text((bx + 14, by), r"\text{ER tube}", pos="right", color="energy")
    small_molecule(c, (bx - 9, by + 1.2), r=0.5, color=SMALL)
    c.arrow((bx - 11, by + 1.2), (bx + 11, by + 1.2), color=SMALL, width=0.9)
    not_to_scale(c, (bx + 10, by - 4.6), pos="below")

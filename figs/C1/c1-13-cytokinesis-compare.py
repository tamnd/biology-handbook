"""C1, Chapter 13, fig:cytokinesis-compare. How the cytoplasm is cut in two, animal against plant, each in three
steps. The animal cell pinches inward with a contractile ring; the plant cell builds a new wall outward with a cell
plate. The ring and the plate, the structure that does the cut, are in the rust-red accent. Both cut in the middle.
A drawing of our own, schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_13 import CYTO, ENVELOPE, FOLLOW, WALL

CODE = "C1"

RA = 1.15         # the radius of the animal cell
BW, BH = 1.15, 1.05   # the half width and half height of the plant box
COLX = {"animal": 2.4, "plant": 7.2}
ROWY = (8.4, 4.6, 0.8)   # the three steps, top to bottom


def nuclei(c, cx, cy, r=0.28):
    for dx in (-0.45, 0.45):
        c.circle((cx + dx, cy), r, color=ENVELOPE, width=1.1, fill=tint(ENVELOPE, 0.9))


def animal(c, cx, cy, waist, ring):
    a = np.linspace(0, 2 * np.pi, 140)
    pts = [(cx + RA * (1 - waist * np.exp(-(np.sin(t) ** 2) * 6)) * np.cos(t), cy + RA * np.sin(t)) for t in a]
    c.polygon(pts, color="ink", width=1.3, fill=tint(CYTO, 0.85))
    nuclei(c, cx, cy)
    if ring:
        inner = RA * (1 - waist)
        c.segment((cx - inner, cy), (cx + inner, cy), color=FOLLOW, width=1.8)


def plant(c, cx, cy, stage):
    c.rounded_rect(cx - BW, cy - BH, cx + BW, cy + BH, 0.12, color=WALL, width=2.6, fill=tint(CYTO, 0.85))
    nuclei(c, cx, cy)
    if stage == 1:
        rng = np.random.default_rng(3)
        for q in rng.uniform((cx - 0.8, cy - 0.08), (cx + 0.8, cy + 0.08), size=(7, 2)):
            c.circle((q[0], q[1]), 0.07, color=FOLLOW, width=0.8, fill=tint(FOLLOW, 0.5))
    elif stage == 2:
        c.segment((cx - 0.45, cy), (cx + 0.45, cy), color=FOLLOW, width=1.8)
    else:
        c.segment((cx - BW, cy), (cx + BW, cy), color=FOLLOW, width=1.8)


@figure("c1-13-cytokinesis-compare", size=(4.77, 3.0),
        alt="Two columns of three steps. Left, an animal cell with no wall: first a round cell with two nuclei; then "
            "a rust-red contractile ring across the middle with a shallow furrow; then a deep furrow nearly pinching "
            "the cell in two. Right, a plant cell drawn as a box with a thick wall: first two nuclei with small "
            "vesicles gathered on the midline; then a short rust-red cell plate growing from the centre; then the "
            "plate reaching the side walls, the box now two cells. The animal pinches inward, the plant builds a wall "
            "outward, and both cut in the middle.")
def cytokinesis_compare(c):
    c.text((COLX["animal"], ROWY[0] + 1.7), "animal cell", pos="above", color="ink")
    c.text((COLX["plant"], ROWY[0] + 1.7), "plant cell", pos="above", color="ink")
    for i, y in enumerate(ROWY, start=1):
        c.label((0.1, y), str(i), pos="right", color="muted", size="footnotesize")

    animal(c, COLX["animal"], ROWY[0], waist=0.0, ring=False)
    animal(c, COLX["animal"], ROWY[1], waist=0.28, ring=True)
    animal(c, COLX["animal"], ROWY[2], waist=0.68, ring=True)

    plant(c, COLX["plant"], ROWY[0], 1)
    plant(c, COLX["plant"], ROWY[1], 2)
    plant(c, COLX["plant"], ROWY[2], 3)

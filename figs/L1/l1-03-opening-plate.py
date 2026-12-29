"""L1, Chapter 3, fig:l1-03-opening-plate (index.md). A river near the sea in section, with rice on one bank and a mangrove on the other. A drawing, not to scale."""

from _l1_03 import CODE, RIVER, SALT_WATER, SOIL, lead, mangrove, rice, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.1
SEA = 1.62           # the height of the river
BED = [(1.92, 1.50), (2.10, 1.02), (2.42, 0.66), (2.9, 0.54), (3.4, 0.58), (3.8, 0.84), (4.05, 1.10), (4.4, 1.24), (W, 1.28)]


@figure("l1-03-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a cut through a river near the sea. On the left bank, behind a low wall of earth, stands a flooded rice field with four green rice plants. In the middle is the "
            "river. On the right bank stands a mangrove tree with thick arching roots, half of them under water. A darker tongue of salt water with an arrow comes in along the bed from "
            "the right. Words name the rice, the wall, the mangrove and the salt water.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(1.85, SEA), *BED, (W, SEA)], fill=RIVER, color=None)
    c.polygon([(2.50, 0.62), *BED[3:], (W, SEA - 0.03), (4.5, 1.56), (3.9, 1.26), (3.4, 0.92), (2.9, 0.70)], fill=SALT_WATER, color=None)
    c.polygon([(0, 1.66), (1.48, 1.66), (1.48, 1.80), (0, 1.80)], fill=RIVER, color=None)
    c.polygon([(0, 0), (0, 1.66), (1.46, 1.66), (1.56, 1.92), (1.72, 1.92), *BED, (W, 0)], fill=SOIL, color="ink", width=0.8)
    c.segment((0, 1.80), (1.51, 1.80), color="water", width=1.1)
    c.segment((1.87, SEA), (W, SEA), color="water", width=1.1)
    for x in (0.27, 0.58, 0.89, 1.20):
        rice(c, x, 1.67, 0.62)
    mangrove(c, 4.62, 1.27, 1.32)
    c.path([(4.05, 1.22), (3.55, 0.82), (2.72, 0.63)], color="ink", width=1.2, arrow="->")
    say(c, 0.72, 2.52, "rice")
    say(c, 1.90, 2.32, "wall")
    lead(c, (1.84, 2.22), (1.66, 1.95))
    say(c, 4.62, 2.84, "mangrove")
    say(c, 3.30, 0.24, "salt water")
    lead(c, (3.22, 0.34), (3.12, 0.62))

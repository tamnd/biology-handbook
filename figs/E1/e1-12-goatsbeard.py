"""E1, Chapter 12, fig:e1-12-goatsbeard (06-a-new-species-in-a-field.md). The chromosomes of Tragopogon miscellus and of
its parents: six kinds in each set. The rods are schematic and all alike."""

from _e1_12 import CODE, GREY, PALE, WARM, rod, sheet, w, words  # noqa: F401
from bhb.figlib import figure

DARK, LIGHT = "accent", "white"


def singles(c, x, y, fill, n=6):
    for k in range(n):
        rod(c, x + (k - (n - 1) / 2) * 0.4, y, 0.72, fill, r=0.065)


def pairs(c, x, y, fill, dash="solid"):
    for k in range(6):
        for d in (-0.08, 0.08):
            rod(c, x + (k - 2.5) * 0.44 + d, y, 0.72, fill, r=0.062, dash=dash if d > 0 else "solid")


@figure("e1-12-goatsbeard", size=(w(1), 5.4 / 2.54), aspect="equal",
        alt="A strip of four stages from left to right, with chromosomes drawn as rods. Stage 1: two parents, Tragopogon"
            " dubius with six pairs of filled rods and Tragopogon pratensis with six pairs of pale rods, each marked 12"
            " chromosomes. Stage 2: the hybrid, with six filled rods and six pale rods that have no exact partners,"
            " marked 12, sterile. Stage 3: the sets double, and next to each rod stands a copy with a broken outline."
            " Stage 4: Tragopogon miscellus, with six filled pairs and six pale pairs, marked 24, fertile.")
def goatsbeard(c):
    sheet(c, 13.4, 5.9)
    c.view(0, 13.4, 0.6, 6.0)
    xs = (1.45, 4.95, 8.45, 11.95)
    for xa, xb in zip(xs, xs[1:]):
        c.arrow((xa + 1.45, 2.95), (xb - 1.45, 2.95), color="ink", width=1.2)
    for k, x in enumerate(xs):
        words(c, x, 5.6, ("two parents", "their hybrid", "the sets double", "a new species")[k])
    words(c, xs[0], 4.95, r"\textit{T. dubius}, 12")
    pairs(c, xs[0], 4.2, DARK)
    words(c, xs[0], 2.45, r"\textit{T. pratensis}, 12")
    pairs(c, xs[0], 1.7, LIGHT)
    singles(c, xs[1], 3.55, DARK)
    singles(c, xs[1], 2.35, LIGHT)
    words(c, xs[1], 1.4, "12, sterile")
    pairs(c, xs[2], 3.55, DARK, "dashed")
    pairs(c, xs[2], 2.35, LIGHT, "dashed")
    words(c, xs[2], 1.4, "each rod is copied")
    pairs(c, xs[3], 3.55, DARK)
    pairs(c, xs[3], 2.35, LIGHT)
    words(c, xs[3], 1.4, "24, fertile")
    words(c, xs[3], 0.92, r"\textit{T. miscellus}")
    words(c, xs[1], 0.92, "no exact partners")
    words(c, xs[2], 0.92, "no cell division")

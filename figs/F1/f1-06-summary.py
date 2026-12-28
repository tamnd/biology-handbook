"""F1, Chapter 6, fig:summary. The chapter in one picture: a crowd of macromolecules, with the four numbers that
describe it, and the chain that links a concentration to a count to a spacing.
"""

from _f1_06 import CODE, blob, pack, ribosome, w, wave  # noqa: F401
from bhb.figlib import figure


@figure("f1-06-summary", size=(w(0.75), 2.8), aspect="equal",
        alt="A single square drawn as the inside of a cell, packed about a quarter full with protein shapes, a"
            " ribosome and a strand of nucleic acid, with thin channels of water between. Four labels stand"
            " beside the picture: the macromolecules are at 300 to 400 grams per litre; they fill about a"
            " quarter of the volume; the spacing from one protein to the next is about six nanometres; and about"
            " six thousand water molecules surround each protein. A short arrow chain along the bottom reads"
            " concentration, then count, then spacing.")
def summary(c):
    # the unit of the canvas is one inch; the square shows 40 nm of a cell, at 0.05 in to the nanometre
    side = 2.0
    c.rounded_rect(0, 0, side, side, 0.05, color="ink", width=1.2, fill="white")
    machine = (0.62, 1.38, 0.5)
    strand = wave(0.12, 0.42, 1.75, 0.09, 2.5, tilt=0.12)
    ribosome(c, *machine)
    c.path(strand, color="ink", width=1.1)
    for i, (x, y, r) in enumerate(pack(side, side, 15, (0.1, 0.14), 0.03, 2, [machine], [(strand, 0.02)])):
        blob(c, x, y, r, seed=i, width=0.8)
    labels = ["300 to 400 g/L", "a quarter full", "6 nm apart", "6000 water molecules", "to each protein"]
    for y, words in zip((1.72, 1.32, 0.92, 0.52, 0.34), labels):
        c.text((side + 0.15, y), "\\strut " + words, pos="right", size="footnotesize", gap=0)
    # the chain along the bottom
    for x, words in ((0.45, "concentration"), (1.85, "count"), (3.1, "spacing")):
        c.text((x, -0.27), "\\strut " + words, size="footnotesize", color="accent")
    c.arrow((0.98, -0.27), (1.5, -0.27), color="muted", width=0.9)
    c.arrow((2.15, -0.27), (2.65, -0.27), color="muted", width=0.9)

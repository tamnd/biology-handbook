"""F3, Chapter 3, fig:amine-gallery. The amino group on three molecules of the body. Methylamine is the simplest
amine; dopamine is a signal of the brain; lysine is an amino acid of proteins. The amino group is a weak base, so at
the pH of the body it mostly carries a proton and a positive charge.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM
PINK = GROUPS["amino group"]

ITEMS = [
    ("CN", "methylamine", "the simplest amine"),
    ("dopamine", "dopamine", "a brain signal"),
    ("lysine", "lysine", "an amino acid"),
]
DX = 2.6 * NM


@figure("f3-03-amine-gallery", size=(w(1), 2.4),
        alt="Three line structures in a row, each with its amino group lit on a magenta patch. Methylamine, on the"
            " left, a single carbon joined to a nitrogen, labelled the simplest amine. Dopamine, in the middle, a"
            " six-sided ring with a short tail ending in an amino group, labelled a brain signal. Lysine, on the"
            " right, a chain with an amino group at each end, labelled an amino acid. A note says the amino group is"
            " a weak base and mostly carries a positive charge in the body.")
def amine_gallery(c):
    for k, (name, label, note) in enumerate(ITEMS):
        x = k * DX
        mol.structure(c, name, at=(x, 0), mark={"amino group": PINK})
        c.text((x, -1.0 * NM), label, pos="below", color=PINK)
        c.text((x, -1.33 * NM), note, pos="below", size="footnotesize", color="mutedtext")

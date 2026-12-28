"""F3, Chapter 3, fig:f3-03-amine-gallery. Methylamine, dopamine and lysine with the proton that the amino group
holds in the body."""

from _f3_03 import NH
from _f3_kit import CODE, Mol, inch, lines, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-03-amine-gallery",
    size=(5.29, 1.9),
    alt="Three line structures in a row, each with its amino group lit on a magenta patch. Methylamine, on"
    " the left, a single carbon joined to a nitrogen, labelled the simplest amine. Dopamine, in the"
    " middle, a six-sided ring with a short tail ending in an amino group, labelled a brain signal."
    " Lysine, on the right, a chain with an amino group at each end, labelled an amino acid. A note says"
    " the amino group is a weak base and mostly carries a positive charge in the body.")
def amine_gallery(c):
    inch(c)
    m = Mol(c, (0.33, 0), "C1 0,0; N:NH3+ C1 30", b=0.32, width=1.1)
    m.patch("N", NH)
    m = Mol(
        c,
        (1.95, 0),
        "C1 0.866,0.5; C2 C1 -90 =; C3 C2 210; C4 C3 150 =; C5 C4 90; C6 C5 30 =; O4:HO C4 210; O3:HO C3 -90;"
        "C7 C1 30; C8 C7 -30; N:NH3+ C8 30",
        "C6-C1",
        b=0.29,
        width=1.1,
    )
    m.patch("N", NH)
    m = Mol(
        c,
        (3.66, -0.05),
        "NZ:H3N+ 0,0; CE NZ -30; CD CE 30; CG CD -30; CB CG 30; CA CB -30; N:NH3+ CA -90 >; C CA 30;"
        "O1 C 90 =; O2:O- C -30",
        b=0.24,
        width=1.1,
    )
    m.patch("NZ", NH)
    m.patch("N", NH)
    for x, words in (
        (0.5, "methylamine|the simplest amine"),
        (2.2, "dopamine|a brain signal"),
        (4.4, "lysine|an amino acid"),
    ):
        lines(c, (x, -0.72), words, pos="below", gap=0)
    lines(
        c,
        (2.5, -1.2),
        "the amino group is a weak base:|in the body it mostly carries a positive charge",
        pos="below",
        gap=0,
        color="muted",
    )

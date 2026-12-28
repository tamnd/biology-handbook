"""F3, Chapter 5, fig:f3-05-chapter-map. The six stops of the chapter, from the mirror to molecules with more than
one centre."""

from _f3_05 import centre, hand
from _f3_kit import CODE, Mol, chapter_map, inch  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-05-chapter-map",
    size=(5.02, 1.6),
    alt="A path with six stops, left to right, each with a small icon and its title below. A smell in the"
    " mirror, with two small hands. The stereocentre, with one carbon and four bonds. The two mirror"
    " forms, with a molecule and its mirror image. Naming the two forms, with the letters R and S. Why"
    " life tells left from right, with a molecule in a shaped pocket. More than one centre, with a chain"
    " and two red dots.")
def draw_chapter_map(c):
    inch(c)

    def smell(p, color):
        p.segment((0, -0.24), (0, 0.24), color="muted", width=0.9, dash="dashed")
        hand(p, (-0.155, 0.01), 0.23, 1, color, 0.9)
        hand(p, (0.155, 0.01), 0.23, -1, color, 0.9)

    def one(p, color):
        centre(Mol(p, (0, 0.02), "C 0,0; W C 145; X C 35; Y C -125 >; Z C -55 /", b=0.22, bare=True), "C", r=2.2)

    def two(p, color):
        p.segment((0, -0.24), (0, 0.24), color="muted", width=0.9, dash="dashed")
        for s in (-1, 1):
            centre(
                Mol(p, (0.15 * s, 0), "C 0,0; H C 90; F C 205; Cl C -50 >", b=0.14, bare=True, flip=s > 0), "C", r=1.7
            )

    def names(p, color):
        p.text((-0.12, 0), "R", pos="center")
        p.text((0.12, 0), "S", pos="center")

    def pocket(p, color):
        p.path(
            [
                (-0.25, 0.06),
                (-0.12, 0.06),
                (-0.12, -0.06),
                (0.02, -0.06),
                (0.1, 0.06),
                (0.25, 0.06),
                (0.2, -0.2),
                (-0.2, -0.2),
            ],
            closed=True,
            fill=tint("protein", 0.72),
            color="ink",
            width=0.9,
        )
        p.path(
            [(-0.1, 0.18), (-0.1, 0.0), (0.0, 0.0), (0.07, 0.1), (0.07, 0.18)],
            closed=True,
            fill=tint("dna", 0.6),
            color="ink",
            width=0.9,
        )

    def pair(p, color):
        centre(
            Mol(p, (-0.2, 0.05), "C1 0,0; C2 C1 -30; C3 C2 30; C4 C3 -30; O2 C2 -90; O3 C3 90", b=0.155, bare=True),
            "C2",
            "C3",
            r=2.2,
        )

    chapter_map(
        c,
        [
            ("A smell in|the mirror", smell),
            ("The|stereocentre", one),
            ("The two|mirror forms", two),
            ("Naming the|two forms", names),
            ("Why life tells|left from right", pocket),
            ("More than|one centre", pair),
        ],
        width=5.02,
        r=0.32,
    )

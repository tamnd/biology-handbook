"""F3, Chapter 6, fig:f3-06-chapter-map. The six stops of the chapter, from the salt-like molecule to the charge at
the pH of the body."""

from _f3_kit import CODE, Mol, ball, both, chapter_map, f, inch, push  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-06-chapter-map",
    size=(5.02, 1.7),
    alt="A path with six stops, left to right. A salt-like molecule, a crystal that behaves like a salt."
    " Resonance spreads a charge, two drawings of the same ion linked by a double-headed arrow. Why an"
    " acid gives up its proton, a small proton leaving a group. The amine takes a proton, a nitrogen group"
    " catching a proton. The charge of an amino acid, a molecule with a plus and a minus end. Charge at"
    " the pH of the body, a pH ruler with a mark at 7. The last stop is drawn in the accent colour.")
def draw_chapter_map(c):
    inch(c)

    def crystal(p, color):
        for i in range(3):
            for j in range(3):
                p.circle(
                    (0.13 * (i - 1), 0.13 * (j - 1)),
                    0.055,
                    color="ink",
                    width=0.7,
                    fill=tint("accent" if (i + j) % 2 else "dna", 0.6),
                )

    def blend(p, color):
        for x, a, b in ((-0.21, "=", "-"), (0.12, "-", "=")):
            Mol(p, (x, 0), f"C 0,0; O1 C 60 {a}; O2 C -60 {b}", b=0.16, bare=True, centre="C=O1 C=O2", width=0.8)
        p.arrow((-0.09, 0), (0.08, 0), width=0.7, both=True)

    def leave(p, color):
        p.text((-0.2, 0), "A", pos="center")
        p.arrow((-0.11, 0), (0.05, 0), width=0.8)
        p.label((0.16, 0), f("H+"), pos="center", color="accent")

    def catch(p, color):
        p.text((-0.14, -0.03), "N", pos="center")
        p.point((-0.16, 0.08), r=1.2)
        p.point((-0.11, 0.08), r=1.2)
        p.label((0.16, 0.0), f("H+"), pos="center", color="accent")
        push(p, (-0.12, 0.12), (0.13, 0.09), bend=-0.08, width=0.8)

    def ends(p, color):
        p.segment((-0.13, 0), (0.13, 0), width=1.0)
        ball(p, (-0.18, 0), 0.075, "$+$", fill="accent", k=0.8)
        ball(p, (0.18, 0), 0.075, "$-$", fill="dna", k=0.75)

    def ruler(p, color):
        p.segment((-0.24, 0), (0.24, 0), width=1.0)
        for i in range(9):
            p.segment((-0.24 + 0.06 * i, 0), (-0.24 + 0.06 * i, 0.05), width=0.7)
        p.segment((0, -0.02), (0, 0.13), color="accent", width=1.6)
        p.text((0, -0.03), "7", pos="below", color="accent")

    chapter_map(
        c,
        [
            ("A salt-like|molecule", crystal),
            ("Resonance|spreads|a charge", blend),
            ("Why an acid|gives up|its proton", leave),
            ("The amine|takes|a proton", catch),
            ("The charge|of an|amino acid", ends),
            ("Charge at|the pH|of the body", ruler),
        ],
        width=5.02,
        r=0.33,
    )

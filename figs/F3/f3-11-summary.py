"""F3, Chapter 11, fig:f3-11-summary. One acyl group with four partners, one move, and one ladder."""

from _f3_11 import acyl, comes, halfstep
from _f3_kit import CODE, Mol, card, chem, f, inch, panels, patch  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-11-summary",
    size=(5.13, 2.7),
    alt="Three panels. The left panel shows the acyl group R-C double bond O with an open bond, and four"
    " small partners fanning off it labelled O-R ester, N amide, S-R thioester and O-CO-R anhydride. The"
    " middle panel shows the one move: a nucleophile arriving at a carbonyl, a tetrahedral intermediate"
    " with a minus charge on the oxygen, and a product carbonyl with a leaving group departing, labelled"
    " add, rest, eliminate. The right panel shows a short ladder, anhydride at the top, then thioester in"
    " the accent colour, then ester, then amide at the bottom, with a downward arrow labelled acyl"
    " transfer runs downhill.")
def summary(c):
    inch(c)

    def family(p):
        m = Mol(p, (-0.48, 0.05), "C:C 0,0; O:O C 90 =; R1:R C 210", b=0.3, width=1.2)
        m.patch("C O R1", "dna", k=0.8, r=0.1)
        for i, (x, name) in enumerate((("OR", "ester"), ("NH2", "amide"), ("SR", "thioester"), ("OCOR", "anhydride"))):
            y = 0.5 - 0.3 * i
            q = m["C"] + (0.08, 0)
            p.segment(q, (-0.22, y * 0.9 + 0.005), color="accent", width=0.9)
            chem(p, (-0.18, y), x, pos="right", gap=0, color="accent")
            p.text((0.2 if i < 3 else 0.27, y), name, pos="right", gap=0)

    def one(p):
        comes(p, (-0.62, 0.33), 0.3)
        p.arrow((-0.2, 0.25), (-0.04, 0.25), width=0.9)
        halfstep(p, (0.42, 0.28), 0.3)
        p.arrow((0.72, 0.02), (0.6, -0.22), width=0.9)
        acyl(p, (0.24, -0.45), "Nu", 0.28, shade=False, hi="X C-X")
        p.label((0.8, -0.5), r"+\;" + f("L-"), pos="center")

    def ladder(p):
        for i, (name, own) in enumerate((("anhydride", 0), ("thioester", 1), ("ester", 0), ("amide", 0))):
            y = 0.52 - 0.32 * i
            card(
                p,
                -0.52,
                y - 0.12,
                0.34,
                y + 0.12,
                fill=tint("accent", 0.85) if own else "white",
                color="accent" if own else "muted",
            )
            p.text((-0.09, y), name, pos="center")
        p.arrow((0.47, 0.6), (0.47, -0.52), color="accent", width=1.4)

    panels(
        c,
        [
            ("the family", family, "one acyl group,|four partners"),
            ("the one move", one, "add, rest,|eliminate"),
            ("the ladder", ladder, "acyl transfer|runs downhill"),
        ],
        high=2.4,
        wide=[1.82, 2.12, 1.22],
        middle=0.08,
    )

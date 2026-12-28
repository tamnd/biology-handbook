"""F3, Chapter 14, fig:f3-14-homolysis. One bond breaks to two ions, or to two radicals."""

from _f3_14 import rad
from _f3_kit import CODE, Mol, card, dots, fish, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-14-homolysis", size=(4.75, 3.2),
        alt="Two ways to break the same bond, drawn side by side with a bond labelled A to B in the middle at the"
            " top. On the left, heterolysis: one full curved arrow takes the pair of electrons to atom B, and the"
            " products are A with a plus charge and B with a minus charge and a lone pair, labelled two ions, one"
            " curved arrow. On the right, homolysis: two fish-hook arrows, each a half-headed arrow, take one"
            " electron to A and one to B, and the products are A with a single dot and B with a single dot,"
            " labelled two radicals, two fish-hook arrows. A caption reads the same bond breaks two ways: send the"
            " pair to one atom for two ions, or one electron to each for two radicals.")
def draw_homolysis(c):
    inch(c)
    Mol(c, (2.18, 1.35), "A1:A 0,0; D1:B A1 0", b=0.4, width=1.4)
    c.arrow((2.1, 1.22), (1.55, 1.02), color="muted", width=1.1)
    c.arrow((2.66, 1.22), (3.2, 1.02), color="muted", width=1.1)
    for x, title in ((1.15, "heterolysis"), (3.6, "homolysis")):
        card(c, x - 1.13, -1.2, x + 1.13, 0.95)
        c.text((x, 0.8), title, pos="center", color="muted")
        c.arrow((x, 0.12), (x, -0.22), width=1.2)
    m = Mol(c, (0.9, 0.35), "A1:A 0,0; D1:B A1 0", b=0.5, width=1.4)
    push(c, m.mid("A1", "D1", 0.5) + (0, 0.04), m["D1"] + (0.0, 0.11), bend=0.12)
    c.label((0.78, -0.45), r"\mathrm{A}^{+}", pos="center")
    c.label((1.54, -0.45), r"\mathrm{B}^{-}", pos="center")
    dots(c, (1.38, -0.45), 180, "accent")
    c.label((1.12, -0.45), "+", pos="center", color="muted")
    lines(c, (1.15, -0.72), "two ions,|one curved arrow", pos="below", gap=0)
    m = Mol(c, (3.35, 0.35), "A1:A 0,0; D1:B A1 0", b=0.5, width=1.4)
    fish(c, m.mid("A1", "D1", 0.55) + (0, 0.05), m["D1"] + (0.0, 0.12), bend=0.11)
    fish(c, m.mid("A1", "D1", 0.45) + (0, 0.05), m["A1"] + (0.0, 0.12), bend=-0.11)
    rad(c, (3.22, -0.45), "A")
    rad(c, (3.98, -0.45), "B", side="left")
    c.label((3.6, -0.45), "+", pos="center", color="muted")
    lines(c, (3.6, -0.72), "two radicals,|two fish-hook arrows", pos="below", gap=0)
    c.text((2.38, -1.38), "the pair goes to one atom, or one electron goes to each", pos="center", color="muted")

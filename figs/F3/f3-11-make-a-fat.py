"""F3, Chapter 11, fig:f3-11-make-a-fat. A fatty acyl group goes from the sulphur of coenzyme A to an oxygen of
glycerol."""

from _f3_11 import acyl
from _f3_kit import CODE, Mol, f, fatty, go, inch, lines, push  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-11-make-a-fat",
    size=(5.29, 2.7),
    alt="A reaction drawn left to right. On the left, a fatty acyl thioester: a long chain R joined to a"
    " carbonyl, joined through a sulphur to a blob marked CoA. Below it, a glycerol drawn as a"
    " three-carbon chain with three O H groups, one of them with its oxygen lone pair marked and a curved"
    " arrow reaching up to the carbonyl carbon of the thioester. After a reaction arrow, on the right: the"
    " acyl group now joined to the glycerol oxygen as an ester, R-CO-O-glycerol, with the thiol HS-CoA"
    " released to one side. A note reads a fatty acyl group moves from the sulphur of coenzyme A onto an"
    " oxygen of glycerol: a thioester becomes an ester.")
def make_a_fat(c):
    inch(c)
    b = 0.34

    def coa(p, y):
        c.rounded_rect(p, y - 0.13, p + 0.46, y + 0.13, 0.07, fill=tint("dna", 0.8), color="ink", width=0.9)
        c.text((p + 0.23, y), "CoA", pos="center")

    m = acyl(c, (0.65, 0.35), "S", b, hi="X C-X")
    coa(m["X"][0] + 0.18, m["X"][1])
    c.segment(m["X"] + (0.07, 0), m["X"] + (0.18, 0), width=1.2)
    g = Mol(
        c,
        (0.72, -0.55),
        "C1 0,0; C2 C1 -30; C3 C2 30; O1:OH C1 90; O2:OH C2 270; O3:OH C3 -30",
        b=b,
        width=1.2,
        hi="O1 C1-O1",
    )
    q = g.lone("O1", 100, color="accent")
    push(c, q + (-0.03, 0.04), m["C"] + (0.0, -0.1), bend=0.05)
    push(c, m.mid("C", "O", 0.5) + (0.05, 0), m["O"] + (0.11, -0.02), bend=-0.12)
    c.text((1.0, 0.82), "fatty acyl thioester", pos="right", gap=0)
    c.text((0.2, -0.98), "glycerol", pos="center")
    go(c, 2.1, 2.6, 0)
    m = acyl(
        c, (3.05, 0.15), "O", b, more="; C1 X 30; C2 C1 -30; C3 C2 30; O2:OH C2 270; O3:OH C3 -30", hi="X C-X X-C1"
    )
    c.text((3.65, 0.6), "an ester", pos="center", color="accent")
    c.label((3.0, -0.62), r"+\;" + f("HS"), pos="center")
    c.segment((3.17, -0.62), (3.28, -0.62), width=1.2)
    coa(3.28, -0.62)
    lines(
        c,
        (2.6, -1.2),
        "a fatty acyl group moves from the sulphur of coenzyme A onto an oxygen|of glycerol: a thioester becomes an ester",
        pos="below",
        gap=0,
        color="muted",
    )

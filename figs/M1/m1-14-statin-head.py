"""M1, Chapter 14, fig:m1-14-statin-head. The end of HMG-CoA and the head of a statin, and how tightly each is held."""

from _m1_14 import INH, SUB, Mol, inch, lines
from bhb.figlib import BACK, figure, tint

B = 0.27


def shade(c, x0, x1, y0, y1):
    c.rounded_rect(x0, y0, x1, y1, 0.08, fill=tint("ink", 0.92), color=None, layer=BACK)


@figure("m1-14-statin-head", size=(5.29, 2.85),
        alt="Panel a: the end of HMG-CoA in blue and the head of a statin in orange, one beside the other. Both begin with a"
            " carboxylate, a carbon with two hydrogens and a carbon with a hydroxyl group; this common part is shaded."
            " HMG-CoA goes on to a carbon with a double-bonded oxygen and to sulfur and CoA. The statin goes on to a carbon"
            " with a hydroxyl group and to a part with rings. Panel b: a scale on which each step is ten times, from 0.01"
            " nanomoles per litre to 10 micromoles per litre. HMG-CoA stands at 6.6 micromoles per litre, the statin at 1"
            " nanomole per litre at first and at 0.1 after some minutes.")
def draw(c):
    inch(c)
    y = 2.05
    head = "C1 0,0; O1:O C1 150 =; O2:O- C1 270; C2 C1 30; C3 C2 -30; "
    shade(c, 0.02, 1.02, y - 0.48, y + 0.32)
    m = Mol(c, (0.33, y), head + "O3:OH C3 247 - 1.15; C7:CH3 C3 318; C4 C3 30; C5 C4 -30; O5:O C5 270 =; S C5 30", b=B, base=SUB)
    m2 = m["S"]
    c.path([(m2[0] + 0.07, m2[1]), (m2[0] + 0.22, m2[1])], color=SUB, width=0.9)
    c.label((m2[0] + 0.23, m2[1]), r"\mathrm{CoA}", pos="right", color=SUB, gap=1)
    lines(c, (1.05, y + 0.50), "end of HMG-CoA", pos="center")
    x = 2.98
    shade(c, x - 0.31, x + 0.69, y - 0.48, y + 0.32)
    k = Mol(c, (x, y), head + "O3:OH C3 270; C4 C3 30; C5 C4 -30; O5:OH C5 270; C6 C5 30; C7 C6 -30 =", b=B, base=INH)
    q = k["C7"]
    c.path([q, (q[0] + 0.17, q[1] + 0.10)], color=INH, width=0.9)
    c.rounded_rect(q[0] + 0.17, q[1] - 0.16, q[0] + 0.77, q[1] + 0.28, 0.06, fill=tint(INH, 0.8), color=INH, width=0.9)
    lines(c, (q[0] + 0.47, q[1] + 0.06), "rings", pos="center", color=INH)
    lines(c, (x + 0.85, y + 0.50), "head of a statin", pos="center")
    lines(c, (2.6, 1.27), "(a) the common part is shaded", pos="center")
    ladder(c)
    lines(c, (2.6, -0.32), "(b) concentration at which half of the sites are filled", pos="center")


def ladder(c):
    """A log scale from 0.01 nM to 10 micromolar; place(v) takes nanomoles per litre."""
    import math

    x0, x1, y = 0.35, 4.95, 0.32

    def place(v):
        return x0 + (x1 - x0) * (math.log10(v) + 2) / 6

    c.path([(x0, y), (x1, y)], color="ink", width=0.9)
    for e, word in ((-2, r"0.01\ \mathrm{nM}"), (-1, "0.1"), (0, r"1\ \mathrm{nM}"), (1, "10"), (2, "100"),
                    (3, r"1\ \mu\mathrm{M}"), (4, r"10\ \mu\mathrm{M}")):
        x = place(10.0**e)
        c.path([(x, y), (x, y - 0.05)], color="ink", width=0.7)
        c.label((x, y - 0.06), word, pos="below", size="small", gap=2, tick=True)
    for v, colour, word in ((0.1, INH, "statin, after|some minutes"), (1.0, INH, "statin,|at first"),
                            (6600.0, SUB, "HMG-CoA")):
        c.point((place(v), y), color=colour, r=3.2)
        lines(c, (place(v), y + 0.08), word, pos="above", color=colour, gap=0)
    c.arrow((place(0.82), y + 0.0), (place(0.125), y + 0.0), color=INH, width=1.4)

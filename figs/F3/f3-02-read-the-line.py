"""F3, Chapter 2, fig:f3-02-read-the-line. Pentane as a line, with the hydrogen atoms that two of its carbons hide."""

from _f3_kit import CODE, Mol, chem, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-read-the-line", size=(4.75, 1.7),
        alt="A skeletal formula of pentane: a zigzag line with five carbon positions, three low and two high,"
            " drawn as five dots joined by four slanted lines. The leftmost dot is labelled end CH3, 3 H hidden,"
            " with a thin line pointing to it. A middle dot is labelled corner CH2, 2 H hidden, with a line"
            " pointing to it. Below the whole zigzag is the molecular formula C5 H12.")
def read_the_line(c):
    inch(c)
    m = Mol(c, (0, 0), "C1 0,0; C2 C1 30; C3 C2 -30; C4 C3 30; C5 C4 -30", b=0.62, width=1.4)
    for k in range(1, 6):
        c.point(m[f"C{k}"], color="accent" if k in (1, 3) else "ink", r=2.6)
    for k, words, x in ((1, r"end $\mathrm{CH_3}$|3 H hidden", 0.0), (3, r"corner $\mathrm{CH_2}$|2 H hidden", 1.07)):
        lines(c, (x, -0.42), words, pos="below", gap=0)
        c.segment((x, -0.07), (x, -0.39), color="muted", width=0.7)
    chem(c, (2.15, -0.6), "C5H12", color="accent")

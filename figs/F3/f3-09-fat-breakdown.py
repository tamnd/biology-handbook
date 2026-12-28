"""F3, Chapter 9, fig:f3-09-fat-breakdown. An elimination makes a double bond in the chain of a fat, and a hydration
adds water across it."""

from _f3_kit import CODE, Mol, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-fat-breakdown",
    size=(5.29, 2.0),
    alt="Three stages of a fatty chain drawn left to right, each shown as a part of a long chain, with the"
    " rest written R and R prime. Stage one: the chain with two single-bonded carbons, each carrying"
    " hydrogens. A reaction arrow labelled elimination, two hydrogens leave, with a carrier taking the"
    " hydrogens, leads to stage two: the same chain now with a carbon-to-carbon double bond and the two"
    " hydrogens gone. A reaction arrow labelled hydration, water adds, with a water molecule arriving,"
    " leads to stage three: the chain with a single bond again, now carrying an O H on one carbon and a"
    " hydrogen on the next. A note reads the cell makes a double bond by elimination, then puts water"
    " across it by hydration.")
def fat_breakdown(c):
    inch(c)
    b = 0.32
    y = 0.25
    Mol(
        c,
        (0.0, y),
        "R:R 0,0; C1:C R -30; C2:C C1 30 - 1.1; R2:R' C2 -30; Ha:H C1 -120; Hc:H C1 -65; Hb:H C2 60; Hd:H C2 115",
        b=b,
        width=1.2,
        hi="Ha C1-Ha Hb C2-Hb",
    )
    c.arrow((1.32, y), (1.97, y), width=1.1)
    c.text((1.64, y + 0.05), "elimination", pos="above")
    lines(c, (1.64, y - 0.05), "two H leave|to a carrier", pos="below", gap=0, color="accent")
    Mol(
        c,
        (2.15, y),
        "R:R 0,0; C1:C R -30; C2:C C1 30 = 1.1; R2:R' C2 -30; Hc:H C1 -90; Hd:H C2 90",
        b=b,
        width=1.2,
        hi="C1=C2",
    )
    c.arrow((3.42, y), (4.07, y), width=1.1)
    c.text((3.74, y + 0.05), "hydration", pos="above")
    c.text((3.74, y - 0.05), "water adds", pos="below", gap=0, color="accent")
    Mol(
        c,
        (4.25, y),
        "R:R 0,0; C1:C R -30; C2:C C1 30 - 1.1; R2:R' C2 -30; O:OH C1 -120; Hc:H C1 -60; Hb:H C2 60; Hd:H C2 115",
        b=b,
        width=1.2,
        hi="O C1-O Hb C2-Hb",
    )
    lines(
        c,
        (2.65, -0.42),
        "the cell makes a double bond by elimination,|then puts water across it by hydration",
        pos="below",
        gap=0,
        color="muted",
    )

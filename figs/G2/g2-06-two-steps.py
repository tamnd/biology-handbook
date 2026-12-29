"""G2, Chapter 6, fig:g2-06-two-steps. The two steps that cut an intron out and join its neighbours, and the swap at the phosphorus."""

import numpy as np
from _g2_06 import CODE, EXON, FIVE, PALE, RNA, THREE, Mol, box, inch, push  # noqa: F401
from bhb.figlib import figure

# one panel for each step; panel (d) is the first step close up
PANELS = 3

R = 0.085


def phos(c, p, word):
    c.circle(p, R, fill="white", color="ink", width=1.1)
    c.text(p, word)


def branch(c, p):
    c.circle(p, 0.1, fill=PALE, color="ink", width=0.9)
    c.text(p, "A")


@figure(
    "g2-06-two-steps",
    size=(5.29, 3.35),
    alt=(
        "Four panels. Panel a: exon 1 and exon 2 as orange boxes with a thin line between them; phosphate 1 stands at the "
        "end of exon 1 and phosphate 2 before exon 2. A red arrow runs from the OH group of a base A in the line to phosphate 1. "
        "Panel b: the line is now a loop that is closed at the A through phosphate 1, with a tail to exon 2. A red arrow runs "
        "from the OH group at the free end of exon 1 to phosphate 2. Panel c: the two exons are joined through phosphate 2 and "
        "the loop with its short tail is free. Panel d: an oxygen atom attacks a phosphorus atom, and another oxygen atom leaves it."
    ))
def two_steps(c):
    inch(c)
    w = 2.61
    for k, (u, v, words) in enumerate(((0, 1.78, "before"), (w, 1.78, "after the first step"), (0, 0, "after the second step"), (w, 0, "the swap at the phosphorus"))):
        c.text((u, v + 1.46), r"\strut\textbf{(" + "abcd"[k] + ")}~" + words, pos="right", gap=0)
    exon = lambda x, y, s, wide=0.62: box(c, x, x + wide, y, 0.24, words=s)  # noqa: E731
    line = dict(color=RNA, width=1.6)

    # (a)
    y = 1.78 + 0.35
    c.path([(0.8, y), (1.75, y)], **line)
    exon(0.2, y, "exon 1"), exon(1.76, y, "exon 2")
    c.text((0.2, y), FIVE, pos="left", gap=2.5)
    c.text((2.38, y), THREE, pos="right", gap=2.5)
    a = np.array([1.4, y])
    c.segment(a, a + (0, 0.3), width=0.9)
    phos(c, (0.92, y), "1"), phos(c, (1.67, y), "2"), branch(c, a)
    c.label(a + (0, 0.36), r"\mathrm{OH}", pos="center")
    c.text(a + (0.1, 0.24), r"$2'$", pos="right", gap=1)
    push(c, a + (-0.14, 0.38), (0.92, y + R + 0.04), bend=0.13)
    c.text((1.14, y), "intron", pos="below", gap=6)

    def lariat(x, y, r=0.3):
        """A loop closed at the A: gives back the place of the A at the foot of the loop."""
        t = np.linspace(-90 + 18, 270 - 18, 40) * np.pi / 180
        foot = np.array([x, y])
        c.path([foot, *[(x + r * np.cos(s), y + r + r * np.sin(s)) for s in t], foot], **line)
        p = np.array([x + r * np.cos(np.radians(198)), y + r + r * np.sin(np.radians(198))])
        return foot, p

    # (b)
    u, y = w, 1.78 + 0.35
    exon(u + 0.2, y, "exon 1")
    c.text((u + 0.2, y), FIVE, pos="left", gap=2.5)
    c.segment((u + 0.82, y), (u + 0.92, y), width=0.9)
    c.label((u + 1.02, y), r"\mathrm{OH}", pos="center")
    c.text((u + 0.92, y), r"$3'$", pos="above", gap=5)
    at, p = lariat(u + 1.5, y + 0.12)
    c.path([at, (u + 1.75, y), (u + 1.9, y)], **line)
    exon(u + 1.9, y, "exon 2", 0.6)
    c.text((u + 2.5, y), THREE, pos="right", gap=2.5)
    phos(c, p, "1"), branch(c, at), phos(c, (u + 1.79, y), "2")
    push(c, (u + 1.03, y - 0.1), (u + 1.78, y - R - 0.04), bend=-0.13)

    # (c)
    y = 0.3
    exon(0.2, y, "exon 1"), exon(0.99, y, "exon 2")
    c.path([(0.82, y), (0.99, y)], **line)
    phos(c, (0.905, y), "2")
    c.text((0.2, y), FIVE, pos="left", gap=2.5)
    c.text((1.61, y), THREE, pos="right", gap=2.5)
    at, p = lariat(1.75, 0.62)
    c.path([at, (2.02, 0.54), (2.14, 0.54)], **line)
    c.label((2.24, 0.54), r"\mathrm{OH}", pos="center")
    c.text((2.08, 0.54), r"$3'$", pos="below", gap=4)
    phos(c, p, "1"), branch(c, at)
    c.text((1.15, 1.05), "intron", pos="center")

    # (d)
    m = Mol(c, (u + 1.05, 0.72), "P 0,0; Oa:HO P 180 0 2.3; Ob:O P 0 - 1.25; U:O P 125 =; D:O- P 235 -; Oc:O P -60 - 1.0; C1 Oa 180 - 0.8; C2 Ob 0 - 1.0; C3 Oc 0 - 1.0", b=0.27, width=1.0,
            hi="Oa", side={"Oa": "below"})
    c.text(m["C1"] + (0.1, 0), r"\strut $2'$ of the A", pos="above", gap=5)
    c.text(m["C2"] + (0.03, 0.0), r"\strut $3'$ of exon 1", pos="right", gap=1)
    c.text(m["C3"] + (0.02, 0), r"\strut $5'$ of the intron", pos="right", gap=1)
    push(c, m["Oa"] + (0.1, 0.05), m["P"] + (-0.09, 0.05), bend=0.12)
    push(c, m.mid("P", "Ob") + (0, 0.05), m["Ob"] + (0.02, 0.1), bend=0.13)

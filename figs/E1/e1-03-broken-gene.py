"""E1, Chapter 3, fig:e1-03-broken-gene. The gene GULO, working and broken.

Top: the twelve exons. Six are still found in the human copy by mansueto2024 (4, 5, 7, 9, 10, 12); inai2003 counted five.
Bottom: 23 letters of exon 10 in eight mammals, read from the assemblies in the UCSC browser (perez2025). The gap is put in one
column for all; its exact place is uncertain by a few letters. The missing letter was reported by ohta1999.
"""

from _e1_03 import w
from bhb.figlib import figure, tint

W, H = w(1), 3.5
ROWS = [("mouse", "CTTCACCCGAGGTGATGACATCC"), ("dog", "CTTCACCCGCGGGGATGACATCC"),
        ("mouse lemur", "CTTCACCCGGGGGGACGACATCC"), ("guinea pig", "CTTCACCCGGGGGGACGACATCC"),
        ("human", "CTTCACCT-GGAGGATGACATCC"), ("chimpanzee", "CTTCACCT-GGAGGATGACATCC"),
        ("orangutan", "CTTCACCC-AGAGGATGACGTCC"), ("macaque", "CTTCACCC-AAGGGATGACATCA")]


@figure("e1-03-broken-gene", size=(W, H), aspect="equal",
        alt="Two parts. Top: the gene GULO of the mouse as twelve filled boxes in a row, numbered 1 to 12, and below it the "
            "human copy, where only the boxes 4, 5, 7, 9, 10 and 12 are filled and the others are empty with dashed edges. "
            "Bottom: 23 letters of box 10 in eight rows. Mouse, dog, mouse lemur and guinea pig have a letter G in the "
            "ninth column. Human, chimpanzee, orangutan and macaque have a gap in that column, marked in colour.")
def broken_gene(c):
    c.view(0, W, 0, H)
    x0 = 1.02
    step = (W - x0 - 0.06) / 12
    for r, (name, have) in enumerate((("mouse", range(1, 13)), ("human", (4, 5, 7, 9, 10, 12)))):
        y = 3.05 - 0.36 * r
        c.segment((x0, y), (W - 0.06, y), color="muted", width=0.9)
        c.text((0.04, y), name, pos="right")
        for k in range(1, 13):
            a = x0 + step * (k - 1) + 0.05
            b = a + step - 0.10
            ok = k in have
            c.polygon([(a, y - 0.10), (b, y - 0.10), (b, y + 0.10), (a, y + 0.10)], fill=tint("muted", 0.45) if ok else "white",
                      color="ink" if ok else "muted", width=0.8, dash="solid" if ok else "dashed")
            if r == 0:
                c.text((0.5 * (a + b), y + 0.27), str(k), pos="center")
    n = len(ROWS[0][1])
    s = (W - x0 - 0.06) / n
    top = 2.02
    # from exon 10 to the letters
    a = x0 + step * 9 + 0.05
    b = a + step - 0.10
    for p, q in (((a, 2.57), (x0, top + 0.14)), ((b, 2.57), (W - 0.06, top + 0.14))):
        c.segment(p, q, color="muted", width=0.7)
    dy = 0.225
    c.polygon([(x0 + 8 * s, top + 0.12), (x0 + 9 * s, top + 0.12), (x0 + 9 * s, top - 7 * dy - 0.12),
               (x0 + 8 * s, top - 7 * dy - 0.12)], fill=tint("accent", 0.80), color=None, width=0)
    for r, (name, seq) in enumerate(ROWS):
        y = top - dy * r
        c.text((0.04, y), name, pos="right")
        for i, ch in enumerate(seq):
            x = x0 + s * (i + 0.5)
            if ch == "-":
                c.segment((x - 0.045, y), (x + 0.045, y), color="accent", width=1.6)
            else:
                c.text((x, y), ch, pos="center", color="ink")
    y = top - 3.5 * dy
    c.segment((0.04, y), (W - 0.06, y), color="muted", width=0.6, dash="dashed")
    c.text((x0 + 8.5 * s, 0.17), "one letter is lost", pos="center")

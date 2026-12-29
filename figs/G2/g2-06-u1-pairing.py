"""G2, Chapter 6, fig:g2-06-u1-pairing. The start of U1 RNA on the border of an exon and an intron, and the test with changed letters."""

import numpy as np  # noqa: F401
from _g2_06 import BASE, CODE, FIVE, PAIR, RNA, THREE, inch  # noqa: F401
from bhb.figlib import figure

STEP = 0.19
SITE = "CAGGUAAGU"  # three bases of the exon and six of the intron
U1 = "GUCCAUUCA"  # places 11 to 3 of U1, printed from 3' to 5'
assert all(PAIR[a] == b for a, b in zip(SITE, U1, strict=True))
AGE = "AUACUUACCUG"  # the first eleven bases of U1 from 5' to 3'; the two U behind the C are pseudouridine
assert AGE[::-1][:9] == U1


def duplex(c, x, y, site, u1, words=""):
    """The site below (5' to 3') and U1 above it (3' to 5'). Two bases that do not fit stand apart."""
    top = y + 0.44
    c.path([(x - 0.18, y), (x + 8 * STEP + 0.18, y)], color=RNA, width=2.2)
    c.path([(x - 0.18, top), (x + 8 * STEP + 0.18, top)], color="muted", width=2.2)
    for k, (a, b) in enumerate(zip(site, u1, strict=True)):
        fits = PAIR[a] == b
        ha = (0.245 if a in "AG" else 0.195) if fits else 0.17
        for s, y0, y1 in ((a, y, y + ha), (b, y + ha if fits else top - 0.17, top)):
            c.rounded_rect(x + k * STEP - 0.082, y0, x + k * STEP + 0.082, y1, 0.015, fill=BASE[s], color="ink", width=0.6)
            c.text((x + k * STEP, (y0 + y1) / 2), r"\smash{" + s + r"}\vphantom{H}")
    c.text((x - 0.18, y), FIVE, pos="left", gap=2)
    c.text((x + 8 * STEP + 0.18, y), THREE, pos="right", gap=2)
    c.text((x - 0.18, top), THREE, pos="left", gap=2)
    c.text((x + 8 * STEP + 0.18, top), FIVE, pos="right", gap=2)


@figure(
    "g2-06-u1-pairing",
    size=(5.29, 2.75),
    alt=(
        "Three small duplexes of RNA. Below is the message from 5' to 3', C A G and then G U A A G U; above is U1 RNA from 3' to 5', "
        "G U C C A U U C A. Panel a: all nine bases pair, and a dashed line marks the border of exon and intron behind the third. "
        "Panel b: the G at the fifth place of the intron is an A, and it stands apart from the C of U1. Panel c: that C of U1 is a U, "
        "and all nine bases pair again."
    ))
def u1_pairing(c):
    inch(c)
    c.text((0, 2.65), r"\strut\textbf{(a)}~the border and U1", pos="right", gap=0)
    x, y = 1.75, 1.72
    duplex(c, x, y, SITE, U1)
    m = x + 2.5 * STEP
    c.path([(m, y - 0.3), (m, y - 0.06)], color="ink", width=1.0, dash="dashed")
    c.text((m - 0.06, y - 0.17), "exon", pos="left", gap=0)
    c.text((m + 0.06, y - 0.17), "intron", pos="right", gap=0)
    c.text((x + 8 * STEP + 0.45, y + 0.44), "U1 RNA", pos="right", gap=0)
    for u, words, site, u1 in ((0.45, r"\textbf{(b)}~one letter of the intron changed", "CAGGUAAAU", U1), (3.2, r"\textbf{(c)}~U1 changed to fit", "CAGGUAAAU", "GUCCAUUUA")):
        c.text((u - 0.45, 1.05), r"\strut " + words, pos="right", gap=0)
        duplex(c, u + 0.0, 0.2, site, u1)
        c.arrow((u + 7 * STEP, -0.02), (u + 7 * STEP, 0.16), color="ink", width=1.0) if u < 1 else c.arrow((u + 7 * STEP, 0.86), (u + 7 * STEP, 0.68), color="ink", width=1.0)

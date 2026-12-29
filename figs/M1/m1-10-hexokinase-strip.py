"""M1, Chapter 10, fig:m1-10-hexokinase-strip (section 4). One round of hexokinase in four steps."""

from _m1_10 import PHOS, atp, lead, lobes, ring, say, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.6


def with_phosphate(c, x, y, r):
    ring(c, x, y, r)
    c.circle((x + r + 0.045, y), 0.052, fill=PHOS, color="ink", width=0.8)


@figure("m1-10-hexokinase-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="A strip of four panels. Each shows the enzyme in plum with a lower lobe, an upper lobe and a cleft that opens to the right. Panel a: the cleft is "
            "open, and a six-sided glucose comes in from the right. Panel b: the upper lobe has turned down over the glucose, and ATP with a chain of three "
            "round phosphates lies beside it. Panel c: the cleft is still closed, and the last phosphate now sits on the glucose. ATP has become ADP with two "
            "phosphates. Panel d: the cleft is open again, and glucose with its phosphate and ADP leave to the right.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-1.05, 1.60, -0.72, 1.00)
    lobes(a, -0.20, 0, 1, 22)
    ring(a, 0.84, 0.10, 0.14)
    a.arrow((0.64, 0.09), (0.30, 0.05), width=1.3)
    say(a, 0.84, -0.17, "glucose")
    a.caption = "the cleft is open"
    lobes(b, -0.20, 0, 1, 0)
    ring(b, -0.29, 0, 0.14)
    atp(b, 0.28, 0)
    lead(b, (0.39, 0.0), (0.66, 0.0))
    say(b, 0.69, 0.0, "ATP", pos="right", gap=0)
    b.caption = "the upper lobe closes"
    lobes(d, -0.20, 0, 1, 0)
    with_phosphate(d, -0.29, 0, 0.14)
    atp(d, 0.28, 0, 2)
    lead(d, (0.39, 0.0), (0.66, 0.0))
    say(d, 0.69, 0.0, "ADP", pos="right", gap=0)
    d.caption = "a phosphate moves over"
    lobes(e, -0.20, 0, 1, 22)
    e.arrow((0.18, 0.05), (0.58, 0.05), width=1.3)
    with_phosphate(e, 0.86, 0.22, 0.14)
    atp(e, 0.98, -0.14, 2)
    e.caption = "both products leave"

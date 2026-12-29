"""G2, Chapter 12, fig:g2-12-dicer-strip, with mech:g2-12-interference. From a long double strand to a cut message."""

from _g2_12 import FIVE, PLUM, RNA, THREE, blob, duplex, inch
from bhb.figlib import figure, tint

PANELS = 4
W, H = 5.29, 3.5
LOW = tint("rna", 0.4)
NAMES = ["Dicer cuts pieces", "a piece is loaded", "one strand is left", "the message is cut"]


@figure("g2-12-dicer-strip", size=(W, H), panels=PANELS, cols=2, share=False,
        alt="Four panels. Panel a: a plum protein, Dicer, sits at the end of a long double strand of RNA; three short double pieces lie at the left. "
            "Panel b: a second plum protein, Argonaute, holds one short double piece. Panel c: one strand of the piece leaves Argonaute, and the other stays in it. "
            "Panel d: the strand in Argonaute is paired with a long message, and the message has a gap at this place.")
def dicer_strip(*panels):
    for k, c in enumerate(panels):
        inch(c)
        c.path([(0, 0), (2.5, 1.22)], color=None, width=0)
        c.caption = NAMES[k]
        if k == 0:
            y = 0.56
            blob(c, 1.42, y + 0.02, 0.33, 0.27, seed=4)
            duplex(c, 1.4, 2.48, y, gap=0.13, low=LOW)
            for i, (a, b) in enumerate(((0.08, 0.3), (0.42, 0.62), (0.7, 0.88))):
                duplex(c, a + 0.045, a + 0.27, b, gap=0.13, low=LOW)
                c.segment((a + 0.27, b + 0.065), (a + 0.315, b + 0.065), color=RNA, width=1.8)
                c.segment((a, b - 0.065), (a + 0.045, b - 0.065), color=LOW, width=1.8)
            c.text((1.42, 0.9), "Dicer", pos="above", gap=0)
        else:
            y = 0.52
            blob(c, 1.25, y + 0.05, 0.52, 0.36, seed=7)
            c.text((1.25, y + 0.44), "Argonaute", pos="above", gap=1)
        if k == 1:
            duplex(c, 0.98, 1.47, y, gap=0.15, low=LOW, top=RNA)
            c.segment((1.47, y + 0.075), (1.54, y + 0.075), color=RNA, width=1.8)
            c.segment((0.91, y - 0.075), (0.98, y - 0.075), color=LOW, width=1.8)
        if k == 2:
            c.segment((0.91, y - 0.075), (1.47, y - 0.075), color=LOW, width=1.8)
            c.spline([(1.95, y + 0.35), (2.1, y + 0.42), (2.28, y + 0.36), (2.45, y + 0.42)], color=RNA, width=1.8)
            c.arrow((1.78, y + 0.16), (1.98, y + 0.27), color="muted", width=1.1)
        if k == 3:
            for a in range(7):
                x = 1.0 + 0.075 * a
                c.segment((x, y - 0.075), (x, y + 0.075), color="muted", width=0.7)
            c.segment((0.91, y - 0.075), (1.47, y - 0.075), color=LOW, width=1.8)
            c.spline([(0.12, y + 0.0), (0.5, y + 0.1), (0.9, y + 0.075), (1.17, y + 0.075)], color=RNA, width=1.8)
            c.spline([(1.27, y + 0.075), (1.6, y + 0.075), (2.0, y + 0.1), (2.36, y + 0.0)], color=RNA, width=1.8)
            c.text((0.12, y), FIVE, pos="left", gap=2), c.text((2.36, y), THREE, pos="right", gap=2)
            c.path([(1.22, y + 0.26), (1.22, y + 0.02)], color="ink", width=1.1, dash="dashed")

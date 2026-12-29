"""G2, Chapter 13, fig:g2-13-sticky-ends (section 3), with mech:g2-13-sticky-join. Two pieces cut by EcoRI meet, pair and are sealed."""

from _g2_13 import CUT, OTHER, STRAND, inch, ladder, ligase, say
from bhb.figlib import MARK, figure, tint

STEP = 0.185
LEFT, RIGHT = "TCAG", "CTGA"
SITE = "AATT"


def ends(c, x, y, n, left=True, right=True):
    for dy, l, r in ((0.075, "5'", "3'"), (-0.075, "3'", "5'")):
        if left:
            c.text((x - 0.02, y + dy), l, pos="left", gap=0)
        if right:
            c.text((x + n * STEP + 0.02, y + dy), r, pos="right", gap=0)


PANELS = 4


@figure("g2-13-sticky-ends", size=(5.29, 3.0), panels=4, cols=2, share=False,
        alt="Four panels. Panel a: a grey double strand T C A G A A T T C T G A with a red stepped cut after the G of each strand. Panel b: the grey left piece, with the end T T A A hanging out below. An orange piece from another DNA comes from the right with A A T T hanging out above. "
            "Panel c: the two ends have paired, and each strand has an open gap in its line. Panel d: a teal enzyme sits on each gap, and the lines are closed.")
def sticky(a, b, c, d):
    top = LEFT + SITE + RIGHT
    n = len(top)
    x0, y = 0.17, 0.55
    for p in (a, b, c, d):
        inch(p, 2.56, 1.08)
    ladder(a, x0, y, top, step=STEP)
    ends(a, x0, y, n)
    xa, xb = x0 + 4 * STEP, x0 + 8 * STEP
    a.path([(xa, y + 0.36), (xa, y), (xb, y), (xb, y - 0.36)], color=CUT, width=1.4, layer=MARK)
    a.caption = "EcoRI cuts in a step"
    lad = lambda p, x, colors, **kw: ladder(p, x, y, top, colors, step=STEP, **kw)
    # the first piece low on the left, the other piece high on the right
    small = 0.165
    xr = 2.39 - n * small
    ladder(b, x0, 0.32, top, step=small, stop=4, low_stop=8)
    ladder(b, xr, 0.80, top, OTHER, step=small, start=4, low_start=8)
    for dy, l, r in ((0.075, "5'", "3'"), (-0.075, "3'", "5'")):
        b.text((x0 - 0.02, 0.32 + dy), l, pos="left", gap=0)
        b.text((2.41, 0.80 + dy), r, pos="right", gap=0)
    b.caption = "two pieces with like ends"
    lad(c, x0, STRAND, stop=4, low_stop=8)
    lad(c, x0, OTHER, start=4, low_start=8)
    ends(c, x0, y, n)
    c.caption = "the ends pair"
    lad(d, x0, STRAND, stop=4, low_stop=8)
    lad(d, x0, OTHER, start=4, low_start=8)
    ends(d, x0, y, n)
    ligase(d, xa, y + 0.265, 0.9)
    ligase(d, xb, y - 0.265, 0.9, turn=180)
    d.caption = "DNA ligase closes the gaps"

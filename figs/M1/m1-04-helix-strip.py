"""M1, Chapter 4, fig:m1-04-helix-strip (section 3). The strip of paper coils when each crease takes the same fold, in four steps."""

from _m1_04 import inch, paper
from bhb.figlib import figure

PANELS = 4
W, H = 5.29, 3.6


@figure("m1-04-helix-strip", size=(W, H), panels=PANELS, cols=2, share=False,
        alt="Four panels with the same strip of seven flat plates. Panel a: the strip is flat and climbs to the right. Panel b: the first two creases are folded, and the "
            "left end curls to the back. Panel c: three creases are folded, the end has made a full turn, and one dashed hydrogen bond joins the NH of the fourth plate "
            "to the oxygen of the first plate, which lies under it. Panel d: all creases are folded, and the strip is a right-handed tube.")
def strip(a, b, d, e):
    for c in (a, b, d, e):
        inch(c)
        c.view(0, 2.54, 0, 1.42)
    kw = dict(half=1.9, rolled=1.0, tilt=14, width=1.4, dot=0.042)
    paper(a, (0.18, 0.22), 0.090, 7, folds=0, **kw)
    a.caption = "flat"
    paper(b, (0.55, 0.22), 0.090, 7, folds=2, start=-200, **kw)
    b.caption = "two folds"
    paper(d, (0.55, 0.22), 0.090, 7, folds=3, start=-300, **kw)
    d.caption = "three folds close a turn"
    paper(e, (1.27, 0.22), 0.090, 7, folds=6, start=-300, **kw)
    e.caption = "all folds"

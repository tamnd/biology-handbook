"""C1, Chapter 7, fig:barr-body (05-the-same-book-different-pages.md). Two cell nuclei side by side. The male nucleus is
evenly speckled. The female nucleus has the same speckle plus one extra small dense lump pressed against the inner
edge: the Barr body, the switched-off X chromosome. A drawing of our own, not a stained micrograph, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_07 import DNA, SHUT, SKIN


CODE = "C1"


def nucleus(c, at, r, barr=False):
    """A nucleus with an even speckle of chromatin; with barr, one dense lump at the inner edge."""
    c.circle(at, r, fill=tint(SKIN, 0.92), color=SKIN, width=1.6)
    rng = np.random.RandomState(7)
    lump = np.array([at[0] + r * 0.83, at[1] + r * 0.1])
    put = []
    for _ in range(4000):
        a, rad = rng.rand() * 2 * np.pi, r * 0.9 * np.sqrt(rng.rand())
        p = np.array([at[0] + rad * np.cos(a), at[1] + rad * np.sin(a)])
        if len(put) < 60 and all(np.hypot(*(p - q)) > 0.115 for q in put):
            put.append(p)
            if not (barr and np.hypot(*(p - lump)) < 0.19):
                c.circle(p, 0.027, fill=tint(DNA, 0.35), color=None)
    if barr:
        c.polygon(shape.place(shape.blob(0.15, 0.1, rough=0.08, rs=shape.rng("barr")), lump, 97), fill=DNA, color=SHUT,
                  width=0.8)
    return lump


@figure("c1-07-barr-body", size=(3.95, 1.95),
        alt="Two cell nuclei. The male nucleus on the left is evenly speckled with chromatin. The female nucleus on "
            "the right has the same even speckle plus one small dense dark lump against its inner edge, the Barr body, "
            "the switched-off X chromosome.")
def barr_body(c):
    inches(c, 3.95, 1.95)
    nucleus(c, (0.7, 1.12), 0.68)
    p = nucleus(c, (2.2, 1.12), 0.68, barr=True)
    c.text((0.7, 0.2), "male cell", pos="center")
    c.text((2.2, 0.2), "female cell", pos="center")
    c.segment((p[0] + 0.06, p[1]), (2.98, p[1]), color="muted", width=0.6)
    lines(c, (3.0, p[1]), r"the Barr body:\\an X that is\\switched off", pos="right", align="left")

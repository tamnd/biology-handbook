"""C1, Chapter 7, fig:barr-body (05-the-same-book-different-pages.md). Two cell nuclei side by side. The male nucleus is
evenly speckled. The female nucleus has the same speckle plus one extra small dense lump pressed against the inner
edge: the Barr body, the switched-off X chromosome. A drawing of our own, not a stained micrograph, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA, SHUT, SKIN

CODE = "C1"


def nucleus(c, cx, cy, r, barr=False):
    """A nucleus with an even speckle of chromatin; with barr, one dense lump at the inner edge."""
    c.circle((cx, cy), r, fill=tint(SKIN, 0.9), color=SKIN, width=1.4)
    rng = np.random.RandomState(7)
    for _ in range(46):
        a, rad = rng.rand() * 2 * np.pi, r * 0.85 * np.sqrt(rng.rand())
        c.point((cx + rad * np.cos(a), cy + rad * np.sin(a)), color=tint(DNA, 0.2), r=1.7)
    if barr:
        lump = (cx - r * 0.6, cy - r * 0.25)
        c.polygon(np.stack([lump[0] + 0.3 * np.cos(np.linspace(0, 2 * np.pi, 24)),
                            lump[1] + 0.24 * np.sin(np.linspace(0, 2 * np.pi, 24))], axis=1),
                  fill=SHUT, color=SHUT, width=1.0)
        return lump


@figure("c1-07-barr-body", size=(3.7, 2.7),
        alt="Two cell nuclei. The male nucleus on the left is evenly speckled with chromatin. The female nucleus on "
            "the right has the same even speckle plus one small dense dark lump against its inner edge, the Barr body, "
            "the switched-off X chromosome.")
def barr_body(c):
    nucleus(c, -1.6, 0.0, 1.3)
    lump = nucleus(c, 1.6, 0.0, 1.3, barr=True)
    c.text((-1.6, -1.6), "male cell", pos="below")
    c.text((1.6, -1.6), "female cell", pos="below")
    c.arrow((0.2, 1.9), (lump[0] + 0.2, lump[1] + 0.2), color="muted", width=0.8)
    c.text((0.2, 2.5), "the Barr body,", pos="above", size="footnotesize")
    c.text((0.2, 2.0), "the switched-off X", pos="above", size="footnotesize")

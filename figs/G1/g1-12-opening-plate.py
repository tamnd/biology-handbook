"""G1, Chapter 12, fig:opening-plate. The Bar eye of the fruit fly. A normal fly has a round eye and one copy of a
short run of bands on its X; a Bar fly has a slit eye and that run doubled, as Bridges saw in 1936. A change you
count in a cross and see in a chromosome.
"""

from _g1_12 import CODE, bands, fly, hbar, w  # noqa: F401
from bhb.figlib import figure


def banded(c, x0, y, segs):
    """A chromosome from x0 along, drawn as runs of bands. segs is a list of (count, shaded): shaded runs are the
    doubled stretch, drawn a little darker and braced. Returns the x reached and the shaded-run centres."""
    x = x0
    hw = 0.14
    gap = 0.17
    shaded_centres = []
    marks = []
    for count, shaded in segs:
        xs = [x + gap * (i + 1) for i in range(count)]
        marks += [(xx, shaded) for xx in xs]
        if shaded:
            shaded_centres.append((xs[0] + xs[-1]) / 2)
        x = xs[-1] + gap
    hbar(c, x0, x, y, hw=hw, colour="ink", fill="white")
    bands(c, [m for m, sh in marks if not sh], y, hw=hw, colour="ink", width=1.3)
    bands(c, [m for m, sh in marks if sh], y, hw=hw, colour="accent", width=2.0)
    return x, shaded_centres


@figure("g1-12-opening-plate", size=(w(1), 3.2), aspect="equal",
        alt="Two fruit flies above two striped bars. On the left, a fly with a large round red eye sits above a bar"
            " marked with a row of dark cross-stripes, with one short stretch of three stripes drawn once and"
            " labelled one copy. On the right, a fly with a narrow slit-shaped eye sits above a bar of the same"
            " stripes, but the same short stretch of three stripes is drawn twice in a row and labelled two copies."
            " An arrow joins the two bars, labelled the Bar mutation is a doubled band, 1936. A line of small text"
            " reads: a change you can count in a cross and see down a microscope.")
def opening_plate(c):
    # left: normal fly, one copy of the stretch
    fly(c, 1.9, 3.7, eye="round", s=1.2)
    c.text((1.9, 4.5), "normal eye", pos="above", size="footnotesize", color="mutedtext")
    xend, cen = banded(c, 0.4, 2.1, [(3, False), (3, True), (3, False)])
    c.text((cen[0], 1.55), "one copy", pos="below", size="footnotesize", color="accent")
    # right: Bar fly, the stretch doubled
    fly(c, 6.9, 3.7, eye="slit", s=1.2)
    c.text((6.9, 4.5), "Bar eye", pos="above", size="footnotesize", color="mutedtext")
    xend2, cen2 = banded(c, 5.0, 2.1, [(3, False), (3, True), (3, True), (3, False)])
    mid = (cen2[0] + cen2[-1]) / 2
    c.text((mid, 1.55), "two copies", pos="below", size="footnotesize", color="accent")
    # the arrow that joins the two bars
    c.arrow((xend + 0.15, 2.1), (4.85, 2.1), color="ink", width=1.0)
    c.text((xend / 2 + 2.4, 2.75), "the Bar mutation is", pos="center", size="footnotesize")
    c.text((xend / 2 + 2.4, 2.45), "a doubled band, 1936", pos="center", size="footnotesize")
    c.text((3.7, 0.75), "a change you can count in a cross and see down a microscope",
           pos="center", size="footnotesize", color="mutedtext")

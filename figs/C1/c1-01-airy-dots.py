"""C1, Chapter 1, fig:airy-dots. Two points of light through a lens, brought closer in three steps. Each point spreads

into a small disc; when the discs merge, no lens can tell there were two. Lengths in micrometres.
"""

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import bio, figure, tint

BLUR = 0.22                                   # the radius of each diffraction disc, in micrometres
SEPS = (0.5, 0.25, 0.1)                       # the centre-to-centre distances of the three panels
CAPTIONS = ("clearly two", "just two", "now one")
assert SEPS[0] > SEPS[1] > SEPS[2]


@figure("c1-01-airy-dots", size=(w(0.9), 1.9), panels=3,
        alt="Three panels, each with two points of light seen through a lens, each spread into a small blurred disc."
            " In the first the discs are 0.5 micrometres apart and clearly two. In the second they are 0.25"
            " micrometres apart and just separate, ringed in the accent colour. In the third they are 0.1 micrometres"
            " apart and merge into one. A scale bar in each panel.")
def airy_dots(*panels):
    for i, (c, sep) in enumerate(zip(panels, SEPS, strict=True)):
        for s in (-1, 1):
            cx = s * sep / 2
            c.circle((cx, 0), BLUR, fill=tint("ink", 0.16), color=None)
            c.circle((cx, 0), BLUR * 0.42, fill=tint("ink", 0.5), color=None)
        if i == 1:                            # the one place where the two just separate
            c.circle((0, 0), sep / 2 + BLUR + 0.03, color="accent", width=1.5)
        c.text((0, -BLUR - 0.12), f"{sep:g} µm", pos="below")
        bio.scale_bar(c, (0.18, -BLUR - 0.46), 0.5)
        c.caption = CAPTIONS[i]

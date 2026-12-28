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
        alt="Three panels, each showing two point sources of light seen through a lens. Each point is not a point"
            " but a small blurred disc. Panel one, the discs far apart: clearly two. Panel two, closer, the discs"
            " overlap, but their bright centres stand apart: still two. Panel three, closer still, the discs merge"
            " into one blob: now one. The centre-to-centre distance is printed under each: 0.5, 0.25 and 0.1"
            " micrometres. The place where the two just separate is outlined in the accent colour.")
def airy_dots(*panels):
    for i, (c, sep) in enumerate(zip(panels, SEPS, strict=True)):
        c.view(-0.62, 0.62, -0.86, 0.42)
        for r, k in ((BLUR, 0.16), (BLUR * 0.42, 0.5)):      # both discs first, then both bright centres
            for s in (-1, 1):
                c.circle((s * sep / 2, 0), r, fill=tint("ink", k), color=None)
        if i == 1:                            # the one place where the two just separate
            c.circle((0, 0), sep / 2 + BLUR + 0.03, color="accent", width=1.5)
        c.text((0, -BLUR - 0.2), f"{sep:g} µm", pos="below")
        bio.scale_bar(c, (-0.25, -BLUR - 0.45), 0.5)
        c.caption = CAPTIONS[i]

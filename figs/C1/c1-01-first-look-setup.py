"""C1, Chapter 1, fig:first-look-setup. Three steps to make a slide: take water from where the green film is, lay one

drop under a cover without trapping a bubble, and light the slide from below through white paper. Not to scale.
"""

import math

from _c1_kit import lines
from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("c1-01-first-look-setup", size=(w(0.92), 2.2), panels=3, share=False,
        alt="Three steps of making a slide. Left: a jar of water, with a dropper taking water from the green film on"
            " the glass, not the clear middle; the dropper tip is ringed in the accent colour. Middle: one drop on a"
            " slide, with a cover slip being lowered from one edge so that no bubble is trapped. Right: the slide on a"
            " phone with a clip lens, lit from below through white paper. Not to scale.")
def first_look_setup(jar, slide, scope):
    for c in (jar, slide, scope):
        c.view(0, 10, -2.0, 11.4)
    # step 1: the jar, with the dropper at the green film on the right wall
    jar.polyline([(0.6, 9), (0.6, 1), (6.0, 1), (6.0, 9)], color="ink", width=1.3)
    jar.region([(0.6, 1), (6.0, 1), (6.0, 7), (0.6, 7)], color="muted")
    jar.segment((0.6, 7), (6.0, 7), color="muted", width=0.8)
    jar.stipple([(5.25 + 0.35 * (i % 2), 4.2 + 0.45 * (i // 2)) for i in range(12)], 0.24, color="ink")
    jar.circle((3.6, 10.2), 0.8, color="ink", width=1.0, fill=tint("ink", 0.9))
    jar.segment((3.75, 9.42), (5.1, 5.9), color="ink", width=1.0)
    jar.circle((5.4, 5.3), 0.85, color="accent", width=1.4)
    lines(jar, (6.4, 5.3), "green\\\\film", pos="right", align="left", color="mutedtext")
    lines(jar, (3.3, 0.5), "take water\\\\from the green", pos="below")
    jar.caption = "where the green is"
    # step 2: one drop on a slide, the cover lowered from one edge
    slide.polygon([(0.6, 3), (9.4, 3), (9.4, 3.8), (0.6, 3.8)], color="ink", width=1.1, fill=tint("ink", 0.95))
    dome = [(3.9 + 1.5 * math.cos(math.radians(a)), 3.8 + 1.0 * math.sin(math.radians(a))) for a in range(0, 181, 15)]
    slide.polygon(dome, color="muted", width=0.9, fill=tint("ink", 0.85))
    slide.segment((1.6, 3.8), (8.2, 7.6), color="ink", width=1.3)
    slide.path([(8.9, 7.2), (8.9, 5.0)], color="muted", width=0.8, arrow="->")
    slide.text((4.6, 6.4), "cover", pos="above")
    lines(slide, (5.0, 2.5), "lower from one edge,\\\\no bubble", pos="below")
    slide.caption = "lower the cover"
    # step 3: the slide on a phone with a clip lens, lit from below
    scope.rounded_rect(1.6, 3.2, 5.6, 11, 0.6, color="ink", width=1.2)
    scope.polygon([(2.0, 8.9), (5.2, 8.9), (5.2, 9.3), (2.0, 9.3)], color="muted", width=0.8)
    scope.circle((3.6, 9.1), 0.55, color="ink", width=1.0, fill=tint("ink", 0.88))
    lines(scope, (6.0, 9.1), "clip lens\\\\and slide", pos="right", align="left")
    scope.polygon([(0.6, 1.0), (6.6, 1.0), (6.6, 1.8), (0.6, 1.8)], color="muted", width=0.8, fill=tint("ink", 0.92))
    for x in (2.6, 3.6, 4.6):
        scope.path([(x, 2.0), (x, 3.0)], color="muted", width=0.7, arrow="->")
    lines(scope, (4.6, 0.6), "white paper,\\\\light from below", pos="below", color="mutedtext")
    scope.caption = "light it from below"

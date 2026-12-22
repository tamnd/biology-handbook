"""C1, Chapter 1, fig:first-look-setup. Three steps to make a slide: take water from where the green film is, lay one

drop under a cover without trapping a bubble, and light the slide from below through white paper. Not to scale.
"""

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import bio, figure, tint


@figure("c1-01-first-look-setup", size=(w(0.9), 2.4), panels=3, share=False,
        alt="Three steps of making a slide. Left: a jar of water, with a dropper taking water from the green film on"
            " the glass, not the clear middle; the dropper tip is ringed in the accent colour. Middle: one drop on a"
            " slide, with a cover slip being lowered from one edge so that no bubble is trapped. Right: the slide on a"
            " phone with a clip lens, lit from below through white paper. Not to scale.")
def first_look_setup(jar, slide, scope):
    # step 1: the jar, with the dropper at the green film on the right wall
    jar.polyline([(2, 9), (2, 1), (8, 1), (8, 9)], color="ink", width=1.3)
    jar.region([(2, 1), (8, 1), (8, 7), (2, 7)], color="muted")
    jar.segment((2, 7), (8, 7), color="muted", width=0.8)
    jar.stipple([(7.1 + 0.35 * (i % 2), 5.0 + 0.45 * (i // 2)) for i in range(10)], 0.22, color="ink")
    jar.circle((5.6, 10.2), 0.8, color="ink", width=1.0, fill=tint("ink", 0.9))
    jar.segment((5.6, 9.5), (7.3, 5.8), color="ink", width=1.0)
    jar.circle((7.3, 5.8), 0.55, color="accent", width=1.4)
    jar.text((9.0, 6.2), "green film", pos="right", size="footnotesize", color="mutedtext")
    jar.text((5, -0.4), "take water", pos="below", size="footnotesize")
    jar.text((5, -1.3), "from the green", pos="below", size="footnotesize")
    jar.caption = "where the green is"

    # step 2: one drop on a slide, the cover lowered from one edge
    slide.polygon([(1, 3), (9, 3), (9, 4), (1, 4)], color="ink", width=1.1, fill=tint("ink", 0.95))
    slide.circle((4.2, 4), 1.0, color="muted", width=0.9, fill=tint("ink", 0.85))
    slide.segment((2.4, 4), (8.0, 6.4), color="ink", width=1.3)
    slide.path([(7.6, 7.0), (8.4, 6.0)], color="muted", width=0.8, arrow="->")
    slide.text((5.6, 6.2), "cover", pos="above", size="footnotesize")
    slide.text((4.2, 2.4), "lower from one edge,", pos="below", size="footnotesize")
    slide.text((4.2, 1.5), "no bubble", pos="below", size="footnotesize")
    bio.not_to_scale(slide, (4.2, -0.4))
    slide.caption = "lower the cover"

    # step 3: the slide on a phone with a clip lens, lit from below
    scope.rounded_rect(3, 2.5, 7, 11, 0.6, color="ink", width=1.2)
    scope.circle((5, 9.2), 0.55, color="ink", width=1.0, fill=tint("ink", 0.88))
    scope.polygon([(3.4, 8.7), (6.6, 8.7), (6.6, 9.1), (3.4, 9.1)], color="muted", width=0.8)
    scope.text((7.2, 9.6), "clip lens", pos="right", size="footnotesize")
    scope.text((7.2, 8.7), "and slide", pos="right", size="footnotesize")
    scope.polygon([(2, 0.6), (8, 0.6), (8, 1.4), (2, 1.4)], color="muted", width=0.8, fill=tint("ink", 0.92))
    for x in (4, 5, 6):
        scope.path([(x, 1.6), (x, 2.4)], color="muted", width=0.7, arrow="->")
    scope.text((5, 0.2), "white paper, light from below", pos="below", size="footnotesize", color="mutedtext")
    scope.caption = "light it from below"

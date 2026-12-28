"""G1, Chapter 1, fig:summary. The chapter's turn in two panels: blending, which mixes forms to one average and loses

them, against units of heredity, which are carried whole, can hide, and return unchanged.
"""

import math

from _g1_01 import CODE, common_flower, peloric_flower, tag, w  # noqa: F401
from bhb.figlib import figure, tint


def shaded_flower(c, x, y, shade, r=0.22):
    for a in range(0, 360, 72):
        px = x + r * math.cos(math.radians(a + 90))
        py = y + r * math.sin(math.radians(a + 90))
        c.circle((px, py), 0.55 * r, color="ink", width=0.9, fill=shade)
    c.circle((x, y), 0.4 * r, color="ink", width=0.9, fill=shade)


def cross_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y - s), (x + s, y + s), color=color, width=1.4)
    c.segment((x - s, y + s), (x + s, y - s), color=color, width=1.4)


def tick_mark(c, x, y, s=0.2, color="ink"):
    c.segment((x - s, y), (x - 0.2 * s, y - 0.7 * s), color=color, width=1.4)
    c.segment((x - 0.2 * s, y - 0.7 * s), (x + s, y + 0.9 * s), color=color, width=1.4)


@figure("g1-01-summary", size=(w(0.95), 3.0), aspect="equal",
        alt="Two panels contrasting the two accounts of heredity. The left panel, headed blending and marked"
            " with a cross, shows two paint pots, one dark and one white, mixing to a single grey; a small"
            " flower below it fades from white to grey across the arrow and does not come back. The right panel,"
            " headed units and marked with a tick, shows a star-shaped parent passing a small tag to a child"
            " whose tag is hidden, then on to a grandchild where the tag shows again as a star-shaped flower in"
            " the accent colour. A line of text below reads: heredity is carried by discrete units, not by a"
            " blend.")
def summary(c):
    c.segment((6.0, 1.0), (6.0, 6.8), color="light", width=0.8)

    # left panel: blending
    cross_mark(c, 1.0, 6.4)
    c.text((1.5, 6.4), "blending", pos="right", size="footnotesize")
    c.rounded_rect(1.1, 4.6, 1.7, 5.3, 0.1, color="ink", width=1.0, fill=tint("ink", 0.3))
    c.rounded_rect(1.1, 3.6, 1.7, 4.3, 0.1, color="ink", width=1.0, fill="white")
    c.arrow((1.9, 5.0), (3.0, 4.6), color="muted", width=0.9)
    c.arrow((1.9, 3.9), (3.0, 4.3), color="muted", width=0.9)
    c.rounded_rect(3.2, 4.1, 3.8, 4.8, 0.1, color="ink", width=1.0, fill=tint("ink", 0.55))
    c.text((3.5, 4.0), "one grey", pos="below", size="footnotesize", color="mutedtext")
    shaded_flower(c, 1.4, 2.2, "white")
    c.arrow((1.9, 2.2), (3.0, 2.2), color="muted", width=0.9)
    shaded_flower(c, 3.5, 2.2, tint("ink", 0.55))
    c.text((3.5, 1.85), "does not come back", pos="below", size="footnotesize", color="mutedtext")

    # right panel: units of heredity
    tick_mark(c, 7.0, 6.4)
    c.text((7.5, 6.4), "units", pos="right", size="footnotesize")
    peloric_flower(c, 7.4, 5.0, s=0.26, colour="accent", filled=True)
    tag(c, 7.4, 4.4, s=0.14)
    c.text((7.4, 5.4), "parent", pos="above", size="footnotesize", color="mutedtext")
    c.arrow((7.9, 4.6), (9.0, 4.3), color="muted", width=0.9)
    common_flower(c, 9.4, 4.0, s=0.26)
    tag(c, 9.4, 3.4, s=0.14, colour="light")
    c.text((9.4, 4.35), "child (hidden)", pos="above", size="footnotesize", color="mutedtext")
    c.arrow((9.9, 3.6), (11.0, 3.3), color="muted", width=0.9)
    peloric_flower(c, 11.3, 3.0, s=0.26, colour="accent", filled=True)
    c.text((11.3, 2.55), "grandchild", pos="below", size="footnotesize", color="mutedtext")

    c.text((6.0, 0.6), "heredity is carried by discrete units, not by a blend", pos="center",
           size="footnotesize")

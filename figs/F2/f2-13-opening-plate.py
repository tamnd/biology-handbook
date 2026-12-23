"""F2, Chapter 13, fig:opening-plate. Berthollet's soda lakes: the same reaction runs both ways."""

from _f2_13 import CODE, flask, w  # noqa: F401
from bhb.figlib import figure


def palm(c, x, y, s=0.5):
    c.path([(x, y), (x + 0.04, y + s)], color="ink", width=0.8)
    for a in (-0.28, -0.14, 0.0, 0.14, 0.28):
        c.path([(x + 0.04, y + s), (x + 0.04 + a, y + s + 0.18 - abs(a) * 0.3)], color="muted", width=0.7)


@figure("f2-13-opening-plate", size=(w(1), 3.0), aspect="auto",
        alt="Two scenes joined by a wide double-headed arrow. On the left, a shallow salt lake in the Egyptian"
            " desert, with a white crust of soda along its shore and palm trees behind. A chemist in early"
            " nineteenth-century dress stoops to scrape the crust. On the right, a laboratory flask in which the same"
            " reaction runs the other way: limestone and salt go in, and soda and a calcium salt come out. A label"
            " under the arrow reads the same reaction runs both ways, and which way depends on how much of each"
            " substance is present.")
def opening_plate(c):
    # left scene: the soda lake
    palm(c, 0.7, 2.0, 0.6)
    palm(c, 1.5, 2.1, 0.5)
    c.region([(0.3, 1.0), (4.2, 1.0), (4.2, 1.5), (0.3, 1.5)], color="muted", k=0.3)   # the lake
    c.path([(0.3, 1.5), (4.2, 1.5)], color="ink", width=0.7)
    # the white soda crust along the shore
    for x0 in (0.5, 1.1, 1.7, 2.3, 2.9, 3.5):
        c.rounded_rect(x0, 1.5, x0 + 0.4, 1.68, 0.05, color="muted", width=0.5, fill="white")
    c.text((2.2, 0.75), "a natron lake", pos="center", size="footnotesize", color="mutedtext")
    # the stooping chemist
    cx = 3.9
    c.circle((cx, 2.3), 0.12, color="ink", width=0.8)       # head
    c.path([(cx, 2.18), (cx + 0.2, 1.85)], color="ink", width=0.8)   # bent back
    c.path([(cx + 0.2, 1.85), (cx + 0.4, 1.7)], color="ink", width=0.8)  # arm to crust
    c.path([(cx + 0.2, 1.85), (cx + 0.1, 1.5)], color="ink", width=0.8)  # leg
    # the wide two-way arrow
    c.arrow((4.6, 2.0), (6.4, 2.0), color="ink", width=1.2, both=True)
    # right scene: the flask running the other way
    flask(c, 8.4, 1.5, s=1.0)
    c.region([(7.88, 1.6), (8.92, 1.6), (8.8, 1.95), (8.0, 1.95)], color="accent", k=0.3)
    c.text((8.4, 3.0), "in the flask", pos="center", size="footnotesize", color="ink")
    c.text((8.4, 0.95), "limestone + salt in", pos="center", size="footnotesize", color="mutedtext")
    c.text((8.4, 0.65), "soda + a calcium salt out", pos="center", size="footnotesize", color="mutedtext")
    # the caption under the arrow
    c.text((5.5, 1.3), "the same reaction runs both ways", pos="center", size="footnotesize", color="ink")
    c.text((5.5, 1.05), "which way depends on how much", pos="center", size="footnotesize", color="mutedtext")
    c.text((5.5, 0.82), "of each substance is present", pos="center", size="footnotesize", color="mutedtext")

"""F9, Chapter 2, fig:f9-02-two-routes. Two answers to one question: through the wall, or through the lungs."""

from _f9_02 import CODE, box, heart_rooms, w, words  # noqa: F401
from bhb.figlib import figure


@figure("f9-02-two-routes", size=(w(1), 2.75), panels=2, cols=2, aspect="equal",
        alt="Two schemes of two rooms with a thick wall between them and a box named lungs above. In scheme a, a "
            "dashed red arrow goes through the wall from the right side to the left side, and a grey arrow brings air "
            "down from the lungs. In scheme b a red arrow goes up from the right side to the lungs, and another comes "
            "down into the left side.")
def routes(a, b):
    for c in (a, b):
        c.view(0, 7.4, 0, 6.6)
        r, l, xa, xb = heart_rooms(c, x0=0.5)
        box(c, 3.7, 5.75, 6.4, 1.0, ["lungs"], color="ink")
    a.segment((r, 2.3), (l - 0.5, 2.3), color="accent", width=1.8, dash="dashed")
    a.arrow((l - 0.5, 2.3), (l + 0.1, 2.3), color="accent", width=1.8)
    a.arrow((l, 5.2), (l, 3.0), color="muted", width=1.5)
    a.text((l + 0.25, 4.3), "\\strut air", pos="right", size="footnotesize", color="mutedtext")
    a.caption = "through the wall"
    b.arrow((r, 2.1), (r, 5.2), color="accent", width=2.2)
    b.arrow((l, 5.2), (l, 2.1), color="accent", width=2.2)
    b.caption = "through the lungs"

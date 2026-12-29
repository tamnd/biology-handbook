"""L1, Chapter 6, fig:l1-06-budding-strip. How one frond of duckweed becomes three, in four steps, seen from above. The
two pockets at the narrow end are where the source says (Zhang et al. 2020, after Hillman 1961); the shapes are drawn."""

from _l1_06 import CODE, GREEN, PALE, WATER, frond, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
S = 0.95


def pocket(c, side):
    c.spline([(side * 0.3, 0.12), (side * 0.52, 0.34), (side * 0.58, 0.62)], color="accent", width=1.6)


@figure("l1-06-budding-strip", size=(w(1), 1.75), panels=PANELS, cols=PANELS, aspect="equal",
        alt="Four panels from left to right, each a drawing of duckweed from above on pale blue water. Panel a: one large"
            " green frond with its narrow end down, and two short red lines at the sides of the narrow end that mark the"
            " pockets. Panel b: a small pale frond sticks out of the pocket on the left. Panel c: the left daughter is"
            " larger, and a second small one sticks out of the pocket on the right. Panel d: the left daughter floats"
            " apart and has a small bud of its own, and the second daughter is still joined to the parent.")
def budding(a, b, c, d):
    for p in (a, b, c, d):
        p.view(-1.85, 1.85, -1.55, 2.15)
        p.rounded_rect(-1.82, -1.5, 1.82, 2.1, 0.2, fill=WATER, color=None)
    frond(a, 0, 0, s=S)
    for side in (-1, 1):
        pocket(a, side)
    a.text((0, -1.12), "two pockets", pos="center", size="footnotesize")
    a.caption = "one frond"
    frond(b, -0.28, 0.32, s=0.42, turn=104, fill=PALE, veins=False)
    frond(b, 0, 0, s=S)
    b.text((0, -1.12), "first bud", pos="center", size="footnotesize")
    b.caption = "a daughter"
    frond(c, -0.2, 0.32, s=0.75, turn=106, fill=PALE)
    frond(c, 0.26, 0.32, s=0.42, turn=-104, fill=PALE, veins=False)
    frond(c, 0, 0, s=S)
    c.text((0, -1.12), "second bud", pos="center", size="footnotesize")
    c.caption = "and another"
    frond(d, 0.72, 0.4, s=0.42, turn=-108, fill=PALE, veins=False)
    frond(d, 0.5, 0.1, s=S)
    frond(d, -0.83, -0.98, s=0.3, turn=-100, fill=PALE, veins=False)
    frond(d, -0.95, -1.2, s=0.78, turn=12)
    d.caption = "two plants"

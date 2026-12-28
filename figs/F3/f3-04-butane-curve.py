"""F3, Chapter 4, fig:f3-04-butane-curve. The energy of butane as its central bond turns: the hills are eclipsed, the
valleys staggered."""

from _f3_kit import CODE, hill, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-04-butane-curve", size=(5.29, 3.1),
        alt="A graph with energy up the page in kilojoules per mole and the turn angle of the central bond along"
            " the page from 0 to 360 degrees. The curve is a smooth wave. It starts at a tall peak of about 19 at"
            " 0 degrees, falls to a shallow valley of about 3.8 at 60 degrees, rises to a middle peak of about 16"
            " at 120 degrees, falls to the lowest valley of 0 at 180 degrees, then mirrors back up to 16 at 240,"
            " down to 3.8 at 300, and up to 19 at 360. A dot marks the peak at 0 degrees, labelled eclipsed; a dot"
            " marks the shallow valley at 60 degrees, labelled gauche; and a dot marks the lowest valley at 180"
            " degrees, labelled anti, lowest.")
def butane_curve(c):
    inch(c)
    wide, k = 4.6, 0.088
    x = lambda a: a / 360 * wide
    hill(c, [x(a) for a in range(0, 361, 60)], [k * v for v in (19, 3.8, 16, 0, 16, 3.8, 19)], color="ink")
    c.arrow((0, -0.36), (0, 2.0), width=0.9)
    c.segment((0, -0.36), (wide, -0.36), width=0.9)
    for a in range(0, 361, 60):
        c.segment((x(a), -0.36), (x(a), -0.41), width=0.9)
        c.text((x(a), -0.43), str(a), pos="below")
    for v in (0, 5, 10, 15, 20):
        c.segment((0, k * v), (-0.05, k * v), width=0.9)
        c.text((-0.07, k * v), str(v), pos="left")
    c.text((-0.25, 2.04), "energy, kilojoules per mole", pos=60)
    c.text((wide / 2, -0.62), "turn of the central bond, degrees", pos="below")
    for a, v, words, q, pos in ((0, 19, "eclipsed", (0.12, 1.72), "right"), (60, 3.8, "gauche", (0.77, 0.27), "below"),
                                (180, 0, "anti, lowest", (2.3, -0.06), "below")):
        c.point((x(a), k * v), color="accent", r=2.6)
        c.text(q, words, pos=pos, color="accent", gap=0)

"""F3, Chapter 9, fig:f3-09-hydrogenation. Hydrogen added across the double bonds of an oil straightens the chains,
and the fat turns solid."""

from _f3_kit import CODE, fatty, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-hydrogenation",
    size=(5.02, 2.6),
    alt="On the left, three fatty acid chains of an oil, each bent by a kink at its red cis double bond, so"
    " that they lie loosely, labelled oil, kinked chains, liquid. An arrow labelled hydrogenation, plus H"
    " two, points to the right. On the right, four straight chains without a double bond lie close"
    " together, labelled fat, straight chains, solid. A note reads adding hydrogen across the double bonds"
    " straightens the chains, so the oil becomes a solid fat.")
def draw_hydrogenation(c):
    inch(c)
    c.text((0.95, 1.05), "oil, kinked chains, liquid", pos="center")
    c.text((4.05, 1.05), "fat, straight chains, solid", pos="center")
    for k, (x, y, _t) in enumerate(((0.05, 0.45, 0), (0.1, -0.05, 0), (0.0, -0.5, 0))):
        fatty(c, (x, y), 18, cis=9, b=0.117, turn=(-3, 6, 0)[k], hi="C9=C10", width=1.1, bare=True)
    for y in (0.55, 0.2, -0.15, -0.5):
        fatty(c, (3.2, y), 18, b=0.117, width=1.1, bare=True)
    c.arrow((2.2, 0.0), (2.95, 0.0), width=1.2)
    c.label((2.57, 0.05), r"+\,\mathrm{H_2}", pos="above", color="accent")
    c.text((2.57, -0.06), "hydrogenation", pos="below", gap=0)
    lines(
        c,
        (2.55, -0.95),
        "adding hydrogen across the double bonds straightens the chains,|so the oil becomes a solid fat",
        pos="below",
        gap=0,
        color="muted",
    )

"""F2, Chapter 11, fig:opening-plate. A drop of dye spreading in water, and never gathering back."""

from _f2_11 import CODE, w  # noqa: F401
from bhb.figlib import figure


def glass(c, x, y0=0.7, y1=2.9):
    c.path([(x - 0.6, y1), (x - 0.55, y0), (x + 0.55, y0), (x + 0.6, y1)], color="ink", width=0.9)


@figure("f2-11-opening-plate", size=(w(1), 3.4), aspect="auto",
        alt="Three glasses of water in a row, read left to right, with a time arrow beneath them pointing right. In"
            " the first glass a single drop of dark dye has just fallen and sits as a tight blob near the top. In the"
            " second glass the dye has spread into a loose cloud. In the third glass the dye has spread evenly, so"
            " the whole glass is one pale, even colour. A curved arrow above the row, pointing from right back to"
            " left, is crossed out, with a note that the even colour never gathers itself back into a drop.")
def opening_plate(c):
    xs = [2.0, 4.2, 6.4]
    # water in each glass, a light region
    for x in xs:
        c.region([(x - 0.56, 0.72), (x + 0.56, 0.72), (x + 0.58, 2.6), (x - 0.58, 2.6)], color="light", k=0.5)
        glass(c, x)
    # glass 1: a tight blob near the top
    c.circle((xs[0], 2.3), 0.2, color="ink", width=0.8, fill="muted")
    # glass 2: a loose cloud of points
    for dx, dy in [(-0.2, 2.1), (0.1, 2.3), (0.25, 1.9), (-0.15, 1.7), (0.0, 2.0), (0.3, 2.2), (-0.3, 1.95)]:
        c.point((xs[1] + dx, dy), color="muted", r=2.2)
    # glass 3: even pale colour
    c.region([(xs[2] - 0.56, 0.72), (xs[2] + 0.56, 0.72), (xs[2] + 0.58, 2.6), (xs[2] - 0.58, 2.6)],
             color="muted", k=0.35)
    # time arrow beneath
    c.arrow((1.3, 0.35), (7.1, 0.35), color="ink", width=0.9)
    c.text((4.2, 0.1), "time", pos="center", size="footnotesize", color="ink")
    # crossed-out reverse arrow above
    c.path([(5.9, 3.25), (4.2, 3.45), (2.5, 3.25)], color="muted", width=0.8)
    c.arrow((2.7, 3.28), (2.5, 3.25), color="muted", width=0.8)
    c.segment((4.05, 3.5), (4.35, 3.2), color="accent", width=1.2)
    c.text((4.2, 3.6), "never runs backwards", pos="center", size="footnotesize", color="accent")

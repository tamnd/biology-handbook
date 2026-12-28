"""E1, Chapter 1, fig:e1-01-life-and-population. A change in one life beside a change in a population: one snowshoe hare
through a year, and one place in winter over many generations. The numbers of hares in the right panel are made up. Our
own drawing, not to scale."""

from _e1_01 import CODE, hare, w  # noqa: F401
from bhb.figlib import figure


@figure("e1-01-life-and-population", size=(w(1), 3.0), panels=2, cols=2, ratios=(1.0, 1.25),
        alt="Two panels. In the left panel one hare is drawn three times with arrows between: brown in summer, white in"
            " winter, brown the next summer. The same two alleles, two open dots, stand beside each drawing. In the"
            " right panel three rows of six winter hares stand for three times: in the first row one hare is brown and"
            " five are white, in the second row three are brown, and in the third row five are brown.")
def life_and_population(a, b):
    a.view(-2.2, 3.3, -0.9, 6.3)
    for k, (y, brown, t) in enumerate(((5.0, True, "summer"), (2.7, False, "winter"), (0.4, True, "summer"))):
        hare(a, 0.0, y, s=0.75, brown=brown)
        a.text((1.35, y + 0.35), t, pos="right")
        for d in (0, 0.42):
            a.circle((1.6 + d, y - 0.25), 0.14, color="ink", width=0.9, fill="white")
        if k < 2:
            a.arrow((-0.1, y - 0.6), (-0.1, y - 1.05), color="ink", width=1.0)
    a.caption = "one hare in one year"
    b.view(-0.8, 6.9, -0.9, 6.3)
    for y, browns, t in ((4.75, {3}, "winter, long ago"), (2.45, {0, 3, 4}, "winter, later"),
                         (0.15, {0, 1, 3, 4, 5}, "winter, later still")):
        for k in range(6):
            hare(b, 0.1 + 1.2 * k, y, s=0.44, brown=k in browns)
        b.text((-0.5, y + 1.15), t, pos="right")
    b.caption = "many hares, many generations"

"""E1, Chapter 1, fig:e1-01-beetle-strip. Evolution in four steps, with made-up numbers of beetles of two inherited
colours. The panels match mech:e1-01-how-a-population-changes. Our own drawing."""

from _e1_01 import CODE, herd, ladybird, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:e1-01-how-a-population-changes


@figure("e1-01-beetle-strip", size=(w(1), 3.4), panels=4, cols=2,
        alt="Four panels of ladybirds seen from above. Panel 1: twelve adults, six black and six red. Panel 2: a black"
            " beetle with an arrow to the words 4 young from all 6 black, and a red beetle with an arrow to the words 8"
            " young from all 6 red. Panel 3: twelve pale outlines on the left are the dead parents, and twelve new"
            " adults on the right are four black and eight red. Panel 4: twelve adults some generations later, two"
            " black and ten red.")
def beetle_strip(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(-0.8, 8.8, -2.75, 0.75)
    herd(p1, 0.85, 0, 6, 12, 6, dx=1.26, dy=1.9, r=0.4)
    p1.caption = "two inherited colours"
    ladybird(p2, 0.6, -0.1, r=0.5, black=True)
    ladybird(p2, 0.6, -1.9, r=0.5)
    for y, t in ((-0.1, "6 black: 4 young"), (-1.9, "6 red: 8 young")):
        p2.arrow((1.6, y), (2.7, y), color="ink", width=1.0)
        p2.text((2.9, y), t, pos="right")
    p2.caption = "unequal numbers of young"
    for k in range(12):
        ladybird(p3, -0.2 + 0.62 * (k % 4), 0.2 - 1.0 * (k // 4), r=0.24, faded=True)
    p3.arrow((2.35, -0.8), (3.35, -0.8), color="ink", width=1.0)
    herd(p3, 4.2, 0.1, 4, 12, 4, dx=1.12, dy=1.12, r=0.38)
    p3.caption = "parents die, young grow up"
    herd(p4, 0.85, 0, 2, 12, 6, dx=1.26, dy=1.9, r=0.4)
    p4.caption = "some generations later"

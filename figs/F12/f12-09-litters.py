"""F12, Chapter 9, fig:f12-09-litters (section 3). Four steps: a litter, the choice, the next litter, ten rounds. Made-up numbers."""

from _f12_09 import MID, RED, dog, put, say, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 2.36
CM = 0.335 / 44        # inches on the page for one centimetre
FIRST = [44, 38, 41, 36, 39, 42]
NEXT = [38, 40, 37, 39, 38, 39]
LATE = [25, 26, 24, 26, 25, 24]
SPOTS = [(-0.31, 1.04), (0.31, 1.04), (-0.31, 0.52), (0.31, 0.52), (-0.31, 0.0), (0.31, 0.0)]


def group(c, tall, coloured=()):
    for i, (v, (x, y)) in enumerate(zip(tall, SPOTS, strict=True)):
        if v:
            c.segment((x - 0.28, y), (x + 0.28, y), color="light", width=0.8)
            dog(c, put(x - 0.04, y, v * CM), "village", fill=RED if i in coloured else MID, k=0.62)


@figure("f12-09-litters", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels with dogs from the side at one scale. Panel a, a litter: six grown dogs from 36 to 44 centimetres. Panel b, the choice: only the two smallest, "
            "in colour. Panel c, their young: six dogs from 37 to 40 centimetres. Panel d, after ten rounds: six dogs of 24 to 26 centimetres. Below each panel stands "
            "the mean: 40, 37, 38.5 and 25 centimetres.")
def litters(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-0.62, 0.62, -0.32, 1.56)
    group(a, FIRST, (1, 3))
    group(b, [v if v in (36, 38) else 0 for v in FIRST], (1, 3))
    group(d, NEXT)
    group(e, LATE)
    for c, words in ((a, "mean 40 cm"), (b, "mean 37 cm"), (d, "mean 38.5 cm"), (e, "mean 25 cm")):
        say(c, 0, -0.20, words)
    a.caption = "a litter"
    b.caption = "the choice"
    d.caption = "their young"
    e.caption = "ten rounds later"

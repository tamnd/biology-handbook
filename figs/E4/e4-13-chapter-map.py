"""E4, Chapter 13, fig:e4-13-chapter-map (index.md). The seven stops of the chapter in two rows, each with a small drawing."""

from _e4_13 import CLEAR, CODE, SKIN, bone, feather, flier, flower, hunter, ichthyosaur, put, sauropod, say, shrew, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
R = 0.42


def fish_lizard(c, x, y):
    c.polygon(put(ichthyosaur(), x - 0.34, y, 0.7), fill=SKIN, color="ink", width=0.7)
    c.circle((x - 0.34 + 0.57, y + 0.012), 0.012, fill="ink", color=None, n=12)


STOPS = [
    (["1~~First", "dinosaurs"], lambda c, x, y: hunter(c, x - 0.33, y - 0.17, 0.65, width=0.6)),
    (["2~~Back in", "the sea"], fish_lizard),
    (["3~~Wings", "of skin"], lambda c, x, y: flier(c, x, y - 0.03, 0.72, width=0.6)),
    (["4~~Weighing", "a giant"], lambda c, x, y: sauropod(c, x - 0.31, y - 0.25, 0.038, width=0.6)),
    (["5~~Feathers"], lambda c, x, y: feather(c, x - 0.24, y - 0.24, 0.68, turn=45, front=0.35, fill=CLEAR, width=0.6, barbs=8)),
    (["6~~Small", "mammals"], lambda c, x, y: shrew(c, x - 0.1, y - 0.08, 0.39, width=0.6)),
    (["7~~First", "flowers"], lambda c, x, y: flower(c, x, y - 0.3, 0.42)),
]


@figure("e4-13-chapter-map", size=(W, H), aspect="equal",
        alt="A road with seven stops in two rows. Large animals on land, in the sea and in the air: first dinosaurs, back in the sea, wings of skin, weighing a giant. Small things: feathers, small mammals, first flowers.")
def chapter(c):
    c.view(0, W, 0, H)
    ya, yb = 2.55, 0.92
    xs = [0.62, 1.94, 3.26, 4.58]
    places = [(x, ya) for x in xs] + [(4.0, yb), (2.6, yb), (1.2, yb)]
    road = [(xs[0], ya), (xs[3], ya), (5.12, ya - 0.25), (5.2, (ya + yb) / 2 - 0.1), (5.0, yb + 0.12), (4.55, yb), (1.2, yb)]
    c.path([road[0], road[1]], color="muted", width=5.0)
    c.spline([road[1], (5.05, ya - 0.2), (5.19, (ya + yb) / 2), (5.0, yb + 0.15), (4.4, yb)], color="muted", width=5.0)
    c.path([(4.42, yb), (1.2, yb)], color="muted", width=5.0)
    say(c, 0.2, 3.34, "large animals on land, in the sea, in the air", pos="right", color="ink")
    say(c, 0.2, 1.62, "small things that tell much", pos="right", color="ink")
    for (words, draw), (x, y) in zip(STOPS, places, strict=True):
        c.circle((x, y), R, fill="white", color="ink", width=1.0, n=60)
        draw(c, x, y)
        say(c, x, y - R - 0.12, words)

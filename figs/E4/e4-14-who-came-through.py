"""E4, Chapter 14, fig:e4-14-who-came-through (07-who-came-through-the-dark.md). Six counts of the share of species lost: Longrich 2016 (55 of 59), Longrich 2012,
During 2022 (three of four, world), Witts 2016 (adjusted), Carvalho 2021, and the dinosaurs other than birds."""

from _e4_14 import OLD2, box, say, w
from bhb.figlib import figure

W, H = w(1), 3.5
ROWS = [
    (["dinosaurs without birds,", "world"], 100, False),
    (["mammals,", "western North America"], 93, False),
    (["lizards and snakes,", "western North America"], 83, False),
    (["all species,", "world, an estimate"], 75, True),
    (["shells of the sea floor,", "Seymour Island"], 61, False),
    (["kinds of plants,", "Colombia"], 45, False),
]


@figure("e4-14-who-came-through", size=(W, H), aspect="equal",
        alt="Six level bars, the share of species lost in percent. Dinosaurs without birds, world: 100. Mammals, western North America: 93. Lizards and snakes, western North America: 83. All "
            "species, world, an estimate: 75, hollow. Shells of the sea floor, Seymour Island: 61. Kinds of plants, Colombia: 45.")
def who(c):
    c.view(0, W, 0, H)
    x0, k, base = 1.95, 0.0289, 0.45
    for i, (words, v, hollow) in enumerate(ROWS):
        y = H - 0.3 - 0.48 * i
        say(c, 0.03, y + 0.08, words, pos="right")
        box(c, x0, y - 0.12, x0 + k * v, y + 0.12, "white" if hollow else OLD2, width=1.1 if hollow else 0.7)
        say(c, x0 + k * v + 0.05, y, str(v), pos="right")
    c.segment((x0, base), (x0 + 100 * k, base), color="ink", width=1.0)
    c.segment((x0, base), (x0, H - 0.1), color="ink", width=1.0)
    for t in (0, 25, 50, 75, 100):
        c.segment((x0 + k * t, base - 0.04), (x0 + k * t, base + 0.0), color="ink", width=1.0)
        say(c, x0 + k * t, base - 0.14, str(t))
    say(c, x0 + 50 * k, 0.12, "share of species lost, in percent")

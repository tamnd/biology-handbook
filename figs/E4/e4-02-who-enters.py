"""E4, Chapter 2, fig:e4-02-who-enters (07-the-holes-in-the-rock-record.md). Which part of a living fauna leaves remains.
Amboseli: behrensmeyer1979 and behrensmeyer2003. Fossils: valentine1989, schopf1978, plotnick2016."""

from _e4_02 import LAST, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.35
ROWS = [
    ("bones on the ground, Amboseli, Kenya", None, None),
    ("species of mammals", 74, "74~\\%"),
    ("species of birds", 100 * 16 / 364, "4~\\%"),
    ("known as fossils", None, None),
    ("shelf snails and bivalves, California", 100 * 538 / 698, "77~\\%"),
    ("all animals of a shore, genera", 40, "40~\\%"),
    ("mammals not under threat, species", 20, "20~\\%"),
    ("mammals under threat, species", 9, "less than 9~\\%"),
]


@figure("e4-02-who-enters", size=(W, H), aspect="equal",
        alt="A bar chart in two groups. Bones on the ground in Amboseli, Kenya: 74 percent of the species of mammals, 4 percent of the species of birds. Known as fossils: shelf snails and bivalves of California 77 percent, all"
            " animals of a shore by genera 40 percent, mammals not under threat 20 percent, mammals under threat less than 9 percent.")
def bars(c):
    c.view(0, W, 0, H)
    x0, one = 2.58, 0.0205
    y = 3.18
    for t, v, lab in ROWS:
        if v is None:
            y -= 0.02
            say(c, 0.02, y, t, pos="right", color="mutedtext")
            y -= 0.36
            continue
        c.polygon([(x0, y - 0.11), (x0 + one * v, y - 0.11), (x0 + one * v, y + 0.11), (x0, y + 0.11)], fill=LAST, color="ink", width=0.7)
        c.polygon([(x0 + one * v, y - 0.11), (x0 + one * 100, y - 0.11), (x0 + one * 100, y + 0.11), (x0 + one * v, y + 0.11)], fill=tint("muted", 0.88), color=None)
        say(c, x0 - 0.08, y, t, pos="left")
        say(c, x0 + one * v + 0.06, y, lab, pos="right")
        y -= 0.37
    c.path([(x0, 0.32), (x0, 3.02)], color="ink", width=1.0)
    c.path([(x0, 0.32), (x0 + one * 100, 0.32)], color="ink", width=0.8)
    for v in (0, 50, 100):
        c.path([(x0 + one * v, 0.32), (x0 + one * v, 0.27)], color="ink", width=0.8)
        c.text((x0 + one * v, 0.15), f"{v}~\\%", pos="center")

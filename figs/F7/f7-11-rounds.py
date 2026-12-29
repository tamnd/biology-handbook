"""F7, Chapter 11, fig:f7-11-rounds. A cluster grows, and each round gives one letter and one picture."""

from _f7_11 import BACK, CODE, COLOUR, GLASS, head, inch, letter, lines, say, spot, tint  # noqa: F401
from bhb.figlib import figure

PANELS = 4

READS = ["TGACT", "CAGTA", "GGTCA"]


def glass(c, x0, x1, y):
    c.rounded_rect(x0, y - 0.1, x1, y, 0.01, fill=GLASS, color="muted", width=0.8, layer=BACK)


def strand(c, x, y, high, new=0.0, dye=None, block=False):
    """An old strand on the glass, with a new one beside it that has grown down from the top to the share new."""
    c.segment((x, y), (x, y + high), color="series1", width=2.4)
    if new:
        end = y + high * (1 - new)
        c.segment((x + 0.065, y + high), (x + 0.065, end), color="series2", width=2.4)
        if dye:
            c.circle((x + 0.15, end), 0.055, fill=COLOUR[dye], color="ink", width=0.5)
        if block:
            c.segment((x + 0.02, end - 0.045), (x + 0.11, end - 0.045), color="ink", width=2.2)


@figure(
    "f7-11-rounds",
    size=(5.29, 3.6),
    alt=(
        "Four panels on a plate of glass. 1: one blue strand stands on the glass. 2: many equal blue strands stand close together. "
        "3: beside each a short orange strand has grown, and a coloured dot and a black bar sit at its end. 4: the dots and bars are "
        "gone. Below, five round pictures of the same three spots. Read from left to right, the first spot gives T G A C T, the second "
        "C A G T A, the third G G T C A."
    ))
def rounds(c):
    inch(c)
    w, gap = 1.22, 0.13
    titles = ["1~one piece", "2~a cluster", "3~add, look", "4~clean"]
    for k, words in enumerate(titles):
        x0 = k * (w + gap)
        head(c, x0, 3.42, words, pos="right", gap=0)
        glass(c, x0, x0 + w, 2.1)
        if k == 0:
            strand(c, x0 + w / 2, 2.1, 0.95)
        else:
            for i in range(5):
                strand(c, x0 + 0.13 + 0.215 * i, 2.1, 0.95, new=0 if k == 1 else 0.45, dye="T" if k == 2 else None, block=k == 2)
    # the pictures
    x0, d = 1.05, 0.86
    lines(c, (0.0, 0.86), "five|pictures", pos="right", align="left", gap=0)
    for r in range(5):
        x = x0 + d * (r + 0.42)
        c.rounded_rect(x - 0.39, 0.32, x + 0.39, 1.42, 0.05, fill="#F6F6F4", color="muted", width=0.8, layer=BACK)
        for (dx, dy), seq in zip(((-0.17, 0.3), (0.17, 0.0), (-0.15, -0.3)), READS):
            spot(c, x + dx, 0.87 + dy, 0.13, seq[r])
        say(c, x, 0.13, f"round {r + 1}")
        c.text((x + 0.29, 1.3), "", color="ink")
    c.arrow((x0, 1.66), (x0 + 5 * d - 0.08, 1.66), color="muted", width=1.4)

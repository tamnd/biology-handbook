"""L5, Chapter 7, fig:l5-07-silhouettes (01-a-bird-you-know.md). Ten common birds as silhouettes at one scale: one inch
is 20 cm. Lengths from the bill to the tail are the middle of the ranges of the sources of the chapter: Bird Society of
Singapore, Scottish Wildlife Trust, Animal Diversity Web, Wikipedia (European robin). Our own drawing."""

from _l5_07 import DARK, lines, put, w
from bhb.figlib import figure

SCALE = 20.0        # cm of a bird in one inch of paper
BIRDS = [           # name in the helper, length in cm, x, y of the feet, the words below
    ("egret", 60, 1.05, 0.72, ["little egret", "60 cm"]),
    ("dove", 30.5, 3.12, 2.86, ["spotted dove", "30 cm"]),
    ("blackbird", 25, 4.55, 2.86, ["blackbird", "25 cm"]),
    ("magpie-robin", 20, 2.78, 1.82, ["magpie-robin", "20 cm"]),
    ("bulbul", 19, 3.87, 1.82, ["bulbul", "19 cm"]),
    ("sparrow", 14, 4.78, 1.82, ["tree sparrow", "14 cm"]),
    ("tit", 14, 2.62, 0.72, ["great tit", "14 cm"]),
    ("robin", 13, 3.42, 0.72, ["robin", "13 cm"]),
    ("tailorbird", 12, 4.18, 0.72, ["tailorbird", "12 cm"]),
    ("wren", 10, 4.92, 0.72, ["wren", "10 cm"]),
]


@figure("l5-07-silhouettes", size=(w(1), 3.55), aspect="equal",
        alt="Ten black silhouettes of birds at one scale, with a bar of ten centimetres. On the left a little egret, 60"
            " centimetres, with a long neck and long legs. Then a spotted dove, 30, a blackbird, 25, a magpie-robin, 20,"
            " with its tail up, a bulbul, 19, with a pointed crest, a tree sparrow, 14, in red, a great tit, 14, a robin,"
            " 13, a tailorbird, 12, with a long bill and a raised tail, and a wren, 10, round, with a short raised tail.")
def silhouettes(c):
    c.view(0, w(1), 0, 3.55)
    for name, cm, x, y, words in BIRDS:
        b = put(c, name, x, y, cm / SCALE)
        b.shadow("accent" if name == "sparrow" else DARK)
        if name == "bulbul":
            c.segment((x - 0.38, y), (x - 0.13, y), color="muted", width=1.2)
            c.segment((x - 0.13, y), (x + 0.42, y), color="muted", width=1.2)
        else:
            c.segment((x - 0.36 * cm / SCALE, y), (x + 0.36 * cm / SCALE, y), color="muted", width=0.6)
        lines(c, x, y - (0.36 if name == "bulbul" else 0.13), words, color="accent" if name == "sparrow" else "ink")
    c.segment((0.25, 3.2), (0.25 + 10 / SCALE, 3.2), color="ink", width=2.2)
    c.text((0.85, 3.2), r"\strut 10 cm", pos="right")

"""G1, Chapter 11, fig:rate-bar. Measured mutation rates per gene per generation for five human genes, on a
logarithmic scale. The rates range about a hundredfold, much of it set by gene size [@griffiths2020].
"""

import math

from _g1_11 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint


OY = 0.8               # baseline, at a rate of 1e-7
PER_DECADE = 1.25      # y per decade of rate
FILL = tint("ink", 0.35)

# (x, rate, gene label lines, rate label)
GENES = [
    (3.9, 1e-4, ["neuro-", "fibromatosis"], "1 in 10,000"),
    (5.6, 1e-4, ["Duchenne", "dystrophy"], "1 in 10,000"),
    (7.3, 3e-5, ["haemophilia", "A"], "3 in 100,000"),
    (9.0, 1e-5, ["achondro-", "plasia"], "1 in 100,000"),
    (10.7, 1e-6, ["Huntington", "disease"], "1 in a million"),
]

AXIS = [(1e-4, "1 in 10,000"), (1e-5, "1 in 100,000"), (1e-6, "1 in a million"), (1e-7, "1 in 10 million")]


def ytop(rate):
    return OY + (math.log10(rate) + 7) * PER_DECADE


@figure("g1-11-rate-bar", size=(w(0.9), 3.2), aspect="auto",
        alt="A bar chart of mutation rate per gene per generation for five human genes, drawn on a logarithmic"
            " scale from one in ten million at the bottom to one in ten thousand at the top. The bars, from"
            " tallest to shortest: neurofibromatosis about one in ten thousand; Duchenne muscular dystrophy"
            " about one in ten thousand; haemophilia A about three in a hundred thousand; achondroplasia about"
            " one in a hundred thousand; Huntington disease about one in a million, the shortest bar. Each bar"
            " is labelled with its gene, and its height is read against dashed lines at each tenfold step. A"
            " note reads the rates differ about a hundredfold, mostly because the genes differ in size.")
def rate_bar(c):
    # y gridlines and axis labels
    c.segment((3.0, OY), (3.0, ytop(1e-4) + 0.3), color="ink", width=1.0)
    for rate, lab in AXIS:
        y = ytop(rate)
        c.segment((3.0, y), (11.6, y), color=tint("ink", 0.12), width=0.6, dash="dashed")
        c.text((2.9, y), lab, pos="left", size="footnotesize", color="mutedtext", math=False)

    for x, rate, lines, ratelab in GENES:
        bar(c, x, OY, ytop(rate), 0.95, fill=FILL, edge="ink")
        for k, line in enumerate(lines):
            c.text((x, OY - 0.2 - 0.38 * k), line, pos="below", size="footnotesize")

    c.text((7.3, ytop(1e-4) + 0.55), "rates differ about a hundredfold, mostly with gene size",
           pos="center", size="footnotesize", color="mutedtext")

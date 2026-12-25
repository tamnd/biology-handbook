"""F1, Chapter 13, fig:genome-sizes. Genome size across life on a logarithmic axis, a range of more than a hundred

thousandfold. The human sits in the middle, below an onion, a lungfish and a lily, so the order on the axis is not
an order of complexity. Sizes from Gregory [gregory2005].
"""

from _f1_13 import CODE, log_x, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1.0e6, 2.0e11          # genome size in base pairs
X0, X1 = 20, 92
TICKS = [(1.0e6, "1 million"), (1.0e9, "1 billion"), (1.0e11, "100 billion")]
POINTS = [
    ("E. coli", 4.6e6, "above", False),
    ("yeast", 1.2e7, "below", False),
    ("fruit fly", 1.4e8, "above", False),
    ("pufferfish", 4.0e8, "below", False),
    ("human", 3.2e9, "above", True),
    ("onion", 1.6e10, "below", False),
    ("lungfish", 1.3e11, "above", False),
    ("Paris japonica", 1.5e11, "below", False),
]


@figure("f1-13-genome-sizes", size=(w(0.9), 2.4), aspect="auto",
        alt="A chart with a logarithmic axis of genome size in base pairs, from one million to about two hundred"
            " billion, marked at a million, a billion and a hundred billion. Points along it name living things. E."
            " coli at about five million. Baker's yeast at about twelve million. A fruit fly at about one hundred"
            " forty million. A pufferfish at about four hundred million. A human at about three point two billion,"
            " drawn dark. An onion at about sixteen billion. A marbled lungfish at about one hundred thirty"
            " billion. The plant Paris japonica at about one hundred fifty billion, the largest. The points show"
            " that genome size ranges over more than a hundred thousandfold and that the largest genomes belong to"
            " a plant and a fish, not to the animals we call most complex.")
def genome_sizes(c):
    def X(v):
        return log_x(v, LO, HI, X0, X1)

    yaxis = 30
    c.segment((X0, yaxis), (X1, yaxis), color="ink", width=1.0)
    for v, name in TICKS:
        x = X(v)
        c.tick((x, yaxis), (0, -1), length=2.4)
        c.text((x, yaxis - 3.2), name, pos="below", size="footnotesize", color="mutedtext")
    c.text(((X0 + X1) / 2, yaxis - 9), "genome size in base pairs", pos="below", size="footnotesize",
           color="mutedtext")

    for name, value, side, dark in POINTS:
        x = X(value)
        c.segment((x, yaxis), (x, yaxis + (9 if side == "above" else -0.0)), color="muted", width=0.4,
                  dash="dotted")
        c.point((x, yaxis), color="ink", r=(3.0 if dark else 2.1))
        yy = yaxis + (12 if side == "above" else 6)
        if side == "above":
            c.text((x, yaxis + 10), name, pos="above", size="footnotesize")
        else:
            c.text((x, yaxis + 4), name, pos="above", size="footnotesize")

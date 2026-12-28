"""F1, Chapter 13, fig:genome-sizes. Genome size across life on a logarithmic axis, a range of more than a hundred
thousandfold. The human sits in the middle, below an onion, a lungfish and a lily, so the order on the axis is not
an order of complexity. Sizes of the animals from [gregory2005], of the onion from [cho2025], of Paris japonica from
[fernandez2024].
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
    ("lungfish", 1.3e11, "below", False),
    ("Paris japonica", 1.5e11, "above", False),
]


@figure("f1-13-genome-sizes", size=(w(0.9), 1.75), aspect="equal",
        alt="A chart with a logarithmic axis of genome size in base pairs, from one million to about two"
            " hundred billion, marked at a million, a billion and a hundred billion. Points along it name living"
            " things. E. coli at about five million. Baker's yeast at about twelve million. A fruit fly at about"
            " one hundred forty million. A pufferfish at about four hundred million. A human at about three"
            " point two billion, drawn dark. An onion at about sixteen billion, about five times the human. A"
            " marbled lungfish at about one hundred thirty billion. The plant Paris japonica at about one"
            " hundred fifty billion, the largest shown. The points show that genome size ranges over more than a"
            " hundred thousandfold and that the largest genomes belong to a plant and a fish, not to the animals"
            " we call most complex.")
def genome_sizes(c):
    # the unit of the canvas is one inch
    y = 0.62

    def at(v):
        return log_x(v, LO, HI, 0.3, 4.65)

    c.segment((0.3, y), (4.65, y), color="ink", width=1.0)
    for v, name in TICKS:
        c.tick((at(v), y), (0, -1), length=4)
        c.text((at(v), y - 0.18), "\\strut " + name, pos="center", size="footnotesize", color="mutedtext")
    c.text((2.475, 0.14), "\\strut genome size in base pairs", pos="center", size="footnotesize", color="mutedtext")
    for name, value, side, dark in POINTS:
        x, top = at(value), 1.4 if side == "above" else 1.02
        c.segment((x, y), (x, top - 0.1), color="muted", width=0.5)
        c.point((x, y), color="ink", r=(3.2 if dark else 2.1))
        # the two largest stand close together: their labels end near their own line
        c.text((x + {"lungfish": -0.21, "Paris japonica": -0.24}.get(name, 0), top), "\\strut " + name, pos="center",
               size="footnotesize")

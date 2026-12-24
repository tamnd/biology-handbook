"""F1, Chapter 12, fig:doubling-times. Doubling times on a logarithmic axis, from a bacterium to the human

population, a range of more than a millionfold. The same doubling arithmetic runs at every pace. Bacterial and cell
rates from Milo and Phillips [milo2015]; reading a rate from a growth curve from Monod [monod1949].
"""

from _f1_12 import CODE, ladder_x, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 10.0, 1.0e8            # doubling time in minutes
X0, X1 = 30, 92
TICKS = [(60.0, "1 h"), (1440.0, "1 day"), (525600.0, "1 year")]
BARS = [
    ("E. coli", 20.0, "20 min", "ink"),
    ("yeast", 90.0, "90 min", "white"),
    ("human cell", 1440.0, "1 day", "white"),
    ("duckweed", 4320.0, "3 days", "white"),
    ("human population", 2.1e7, "40 years", "white"),
]


@figure("f1-12-doubling-times", size=(w(0.85), 2.3), aspect="auto",
        alt="A chart with a logarithmic axis of doubling time, from about ten minutes to about a hundred years,"
            " marked at one hour, one day and one year. Five bars grow from the left. E. coli in rich food is"
            " shortest at about twenty minutes and drawn dark. Baker's yeast at about ninety minutes. A human cell"
            " in a dish at about one day. Duckweed on a windowsill at about three days. The human population of the"
            " last century is longest at about forty years. The bars span more than a millionfold in time, which"
            " shows the same doubling arithmetic runs at paces from minutes to decades.")
def doubling_times(c):
    def X(v):
        return ladder_x(v, LO, HI, X0, X1)

    ytop, ystep = 62, 11
    ybase = ytop - ystep * len(BARS) - 6
    c.segment((X0, ybase), (X1, ybase), color="ink", width=1.0)
    for v, name in TICKS:
        x = X(v)
        c.tick((x, ybase), (0, -1), length=2.2)
        c.text((x, ybase - 3), name, pos="below", size="footnotesize", color="mutedtext")
        c.segment((x, ybase), (x, ytop), color="muted", width=0.3, dash="dotted")
    c.text(((X0 + X1) / 2, ybase - 9), "doubling time", pos="below", size="footnotesize", color="mutedtext")

    for i, (name, value, label, fill) in enumerate(BARS):
        y = ytop - i * ystep
        xb = X(value)
        width = 1.6 if fill == "ink" else 1.1
        c.rounded_rect(X0, y - 3.0, max(xb, X0 + 0.6), y + 3.0, 1.2, color="ink", width=width, fill=fill)
        c.text((X0 - 2, y), name, pos="left", size="footnotesize")
        c.text((xb + 1.2, y), label, pos="right", size="footnotesize", color="mutedtext")

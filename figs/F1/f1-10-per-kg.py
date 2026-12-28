"""F1, Chapter 10, fig:per-kg. The power for each kilogram, on a logarithmic axis, from the Sun to a shrew. Every

living thing lies far above the Sun, and smaller animals lie higher still. Sun from Milo and Phillips [milo2015].
"""

from _f1_10 import CODE, ladder_x, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1.0e-4, 100.0          # watts for each kilogram
X0, X1 = 34, 92
DECADES = [(1.0e-4, "0.0001"), (1.0e-2, "0.01"), (1.0, "1"), (100.0, "100")]
BARS = [
    ("Sun", 1.9e-4, "0.0002", "white"),
    ("elephant", 0.4, "0.4", "white"),
    ("human", 1.4, "1.4", "ink"),
    ("mouse", 8.0, "8", "white"),
    ("shrew", 25.0, "25", "white"),
]


@figure("f1-10-per-kg", size=(w(0.85), 2.2), aspect="auto",
        alt="A chart with a logarithmic axis of power for each kilogram, in watts per kilogram, running from"
            " about one ten-thousandth to about one hundred. Five horizontal bars climb from left to right. The"
            " lowest, the Sun, sits at about two ten-thousandths of a watt a kilogram. Far to its right an"
            " elephant sits at about four tenths, a human at about one point four and drawn dark, a mouse at"
            " about eight, and a shrew at about twenty-five. The gap between the Sun and every living thing is"
            " wide, more than three powers of ten, which shows that a kilogram of any animal burns far brighter"
            " than a kilogram of the Sun, and that smaller animals burn brightest of all.")
def per_kg(c):
    def X(v):
        return ladder_x(v, LO, HI, X0, X1)

    ytop, ystep = 70, 12
    ybase = ytop - ystep * len(BARS) - 6
    c.segment((X0, ybase), (X1, ybase), color="ink", width=1.0)
    for v, name in DECADES:
        x = X(v)
        c.tick((x, ybase), (0, -1), length=2.2)
        c.text((x, ybase - 3), name, pos="below", size="footnotesize", color="mutedtext")
        c.segment((x, ybase), (x, ytop), color="muted", width=0.3, dash="dotted")
    c.text(((X0 + X1) / 2, ybase - 9), "power for each kilogram (W/kg)", pos="below", size="footnotesize",
           color="mutedtext")

    for i, (name, value, label, fill) in enumerate(BARS):
        y = ytop - i * ystep
        xb = X(value)
        width = 1.6 if fill == "ink" else 1.1
        c.rounded_rect(X0, y - 3.2, max(xb, X0 + 0.6), y + 3.2, 1.2, color="ink", width=width, fill=fill)
        c.text((X0 - 2, y), name, pos="left", size="footnotesize")
        c.text((xb + 1.2, y), label, pos="right", size="footnotesize", color="mutedtext")

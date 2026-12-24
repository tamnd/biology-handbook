"""F1, Chapter 9, fig:three-rates. The synthesis rates of the three making-machines of E. coli, on a logarithmic axis.

The DNA polymerase is about fifty times faster than the ribosome. Rates gathered in Milo and Phillips [milo2015].
"""

from _f1_09 import CODE, ladder_x, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 10.0, 1000.0          # monomers added each second
X0, X1 = 30, 96
DECADES = [(10.0, "10"), (100.0, "100"), (1000.0, "1000")]
BARS = [
    ("ribosome (protein)", 18.0, 22.0, "ink"),
    ("RNA polymerase (RNA)", 40.0, 80.0, "white"),
    ("DNA polymerase (DNA)", 500.0, 1000.0, "ink"),
]


@figure("f1-09-three-rates", size=(w(0.85), 2.0), aspect="auto",
        alt="A chart with a logarithmic axis of synthesis rate in monomers added each second, marked at ten, one"
            " hundred and one thousand. Three horizontal bars. The top bar, the ribosome building protein, sits at"
            " about twenty amino acids a second. The middle bar, the RNA polymerase copying DNA into RNA, runs from"
            " about forty to eighty nucleotides a second. The bottom bar, the DNA polymerase copying DNA, runs from"
            " about five hundred to one thousand nucleotides a second and is drawn thick and dark. The three bars"
            " climb from left to right, which shows the DNA polymerase is about fifty times faster than the ribosome.")
def three_rates(c):
    def X(v):
        return ladder_x(v, LO, HI, X0, X1)

    ytop, ystep = 60, 20
    ybase = ytop - ystep * len(BARS) - 6
    c.segment((X0, ybase), (X1, ybase), color="ink", width=1.0)
    for v, name in DECADES:
        x = X(v)
        c.tick((x, ybase), (0, -1), length=2.2)
        c.text((x, ybase - 3), name, pos="below", size="footnotesize", color="mutedtext")
        c.segment((x, ybase), (x, ytop), color="muted", width=0.3, dash="dotted")
    c.text(((X0 + X1) / 2, ybase - 9), "rate (monomers per second)", pos="below", size="footnotesize",
           color="mutedtext")

    for i, (name, lo, hi, fill) in enumerate(BARS):
        y = ytop - i * ystep
        xa, xb = X(lo), X(hi)
        width = 1.6 if fill == "ink" and hi > 100 else 1.1
        c.rounded_rect(xa, y - 3.2, xb, y + 3.2, 1.4, color="ink", width=width, fill=fill)
        c.text((X0 - 2, y), name, pos="left", size="footnotesize")

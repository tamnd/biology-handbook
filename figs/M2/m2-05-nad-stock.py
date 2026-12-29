"""M2, Chapter 5, fig:m2-05-nad-stock. How long the NAD of a sprinting muscle would last if it did not come back."""

from _m2_05 import Graph, inch, lines, square
from bhb.figlib import figure

STOCK = (1.5, 1.9)  # NAD+ in mmol for each kg of dry muscle, White and Schenk 2012
USE = (76.1 - 2.7) / 30  # lactate made in a second, mmol for each kg of dry muscle, Parolin 1999
CYTOSOL = 0.15 / 0.50  # the share of the cytosol, White and Schenk 2012


@figure("m2-05-nad-stock", size=(5.30, 2.55),
        alt="(a) A graph with seconds across, from 0 to 1, and the NAD plus that is left up, in millimoles for each"
            " kilogram of dry muscle, from 0 to 2. A band for the whole muscle falls from 1.5 to 1.9 at the start to"
            " zero between 0.6 and 0.8 seconds. A lower line for the cytosol falls from 0.5 to zero at 0.2 seconds."
            " (b) Two rows of eight squares. In the upper row, before the sprint, all squares are open. In the lower"
            " row, less than a second later, all are full, and the word stop stands beside them.")
def draw(c):
    inch(c)
    g = Graph(c, 2.45, 1.55, (0, 1.0), (0, 2.0), xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), yticks=(0, 0.5, 1.0, 1.5, 2.0),
              xlabel="seconds of sprint", ylabel=r"$\mathrm{NAD^+}$ left (mmol/kg)", at=(0.30, 0.0))
    from bhb.figlib import tint
    lo, hi = STOCK
    c.path([g(0, lo), g(0, hi), g(hi / USE, 0), g(lo / USE, 0)], closed=True, fill=tint("series1", 0.70), color="series1", width=1.0)
    cy = CYTOSOL * (lo + hi) / 2
    c.path([g(0, cy), g(cy / USE, 0)], color="series2", width=1.6, dash="dashed")
    lines(c, g(0.42, 1.32), "whole muscle", pos="right", color="series1", gap=0)
    lines(c, g(0.028, 0.63), "cytosol", pos="right", color="series2", gap=0)
    lines(c, (1.45, -0.52), "(a)~the stock", pos="below", gap=0)
    x0 = 3.32
    for y, full, word in ((1.30, False, "at the start"), (0.42, True, "less than a second later")):
        lines(c, (x0 - 0.07, y + 0.17), word, pos="above right", gap=0)
        for k in range(8):
            square(c, (x0 + 0.225 * k, y), full=full, r=0.075, word=None)
    c.arrow((x0 + 0.79, 1.12), (x0 + 0.79, 0.86), color="muted", width=1.1)
    lines(c, (x0 + 0.79, 0.25), "no empty carrier: stop", pos="below", gap=0)
    lines(c, (x0 + 0.79, -0.52), "(b)~the carriers", pos="below", gap=0)

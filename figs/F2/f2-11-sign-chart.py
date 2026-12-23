"""F2, Chapter 11, fig:sign-chart. The four cases of the free energy change."""

from _f2_11 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-11-sign-chart", size=(w(0.85), 3.2), aspect="auto",
        alt="A two by two table. The columns are delta H negative, heat out, and delta H positive, heat in. The"
            " rows are delta S positive, entropy up, and delta S negative, entropy down. The top-left cell, delta H"
            " negative and delta S positive, reads spontaneous at every temperature. The bottom-right cell, delta H"
            " positive and delta S negative, reads spontaneous at no temperature. The top-right cell, delta H"
            " positive and delta S positive, reads spontaneous at high temperature, entropy wins. The bottom-left"
            " cell, delta H negative and delta S negative, reads spontaneous at low temperature, enthalpy wins.")
def sign_chart(c):
    x0, x1, x2 = 1.4, 3.1, 4.8
    y0, y1, y2 = 0.6, 2.0, 3.4
    # grid
    for xx in (x0, x1, x2):
        c.segment((xx, y0), (xx, y2), color="ink", width=0.7)
    for yy in (y0, y1, y2):
        c.segment((x0, yy), (x2, yy), color="ink", width=0.7)
    # column headers
    c.label(((x0 + x1) / 2, y2 + 0.35), r"\Delta H < 0", pos="center", size="footnotesize", color="ink")
    c.text(((x0 + x1) / 2, y2 + 0.12), "heat out", pos="center", size="footnotesize", color="mutedtext")
    c.label(((x1 + x2) / 2, y2 + 0.35), r"\Delta H > 0", pos="center", size="footnotesize", color="ink")
    c.text(((x1 + x2) / 2, y2 + 0.12), "heat in", pos="center", size="footnotesize", color="mutedtext")
    # row headers
    c.label((x0 - 0.2, (y1 + y2) / 2 + 0.12), r"\Delta S > 0", pos="left", size="footnotesize", color="ink")
    c.text((x0 - 0.2, (y1 + y2) / 2 - 0.15), "entropy up", pos="left", size="footnotesize", color="mutedtext")
    c.label((x0 - 0.2, (y0 + y1) / 2 + 0.12), r"\Delta S < 0", pos="left", size="footnotesize", color="ink")
    c.text((x0 - 0.2, (y0 + y1) / 2 - 0.15), "entropy down", pos="left", size="footnotesize", color="mutedtext")
    # cells
    c.region([(x0, y1), (x1, y1), (x1, y2), (x0, y2)], color="light", k=0.6)       # top-left: always
    c.region([(x1, y0), (x2, y0), (x2, y1), (x1, y1)], color="light", k=0.2)       # bottom-right: never
    c.text(((x0 + x1) / 2, (y1 + y2) / 2 + 0.12), "runs at", pos="center", size="footnotesize", color="accent")
    c.text(((x0 + x1) / 2, (y1 + y2) / 2 - 0.15), "every T", pos="center", size="footnotesize", color="accent")
    c.text(((x1 + x2) / 2, (y1 + y2) / 2 + 0.12), "high T:", pos="center", size="footnotesize", color="ink")
    c.text(((x1 + x2) / 2, (y1 + y2) / 2 - 0.15), "entropy wins", pos="center", size="footnotesize", color="ink")
    c.text(((x0 + x1) / 2, (y0 + y1) / 2 + 0.12), "low T:", pos="center", size="footnotesize", color="ink")
    c.text(((x0 + x1) / 2, (y0 + y1) / 2 - 0.15), "enthalpy wins", pos="center", size="footnotesize", color="ink")
    c.text(((x1 + x2) / 2, (y0 + y1) / 2 + 0.12), "runs at", pos="center", size="footnotesize", color="mutedtext")
    c.text(((x1 + x2) / 2, (y0 + y1) / 2 - 0.15), "no T", pos="center", size="footnotesize", color="mutedtext")

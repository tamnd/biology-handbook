"""F2, Chapter 15, fig:opening-plate. The same drops of acid: water crashes, the buffer holds."""

from _f2_15 import CODE, dropper, glass, ph_gauge, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-15-opening-plate", size=(w(1), 3.0), aspect="auto",
        alt="Two tall glasses side by side, each with a dropper of acid above it and a pH dial beside it. The left"
            " glass holds plain water; a few drops of acid send its dial crashing from the middle, near pH 7, almost"
            " to the bottom, near pH 2. The right glass holds a buffer; the same few drops of acid move its dial by"
            " only a hair, and it stays near pH 7. A label reads the same drops of acid, two very different results."
            " Below, a small drawing of a drop of blood with the number pH 7.4 printed on it.")
def opening_plate(c):
    # left: plain water, the dial crashes
    glass(c, 2.0, 0.9, fill="muted")
    dropper(c, 2.0, 3.6, 3.0)
    g1 = ph_gauge(c, 3.1, 0.9, 2.9, 2.4)
    c.text((2.0, 0.6), "plain water", pos="below", size="footnotesize", color="ink")
    c.arrow((3.45, g1(7.0)), (3.45, g1(2.6)), color="accent", width=1.0)
    # right: the buffer holds
    glass(c, 6.2, 0.9, fill="accent")
    dropper(c, 6.2, 3.6, 3.0)
    ph_gauge(c, 7.3, 0.9, 2.9, 7.0)
    c.text((6.2, 0.6), "a buffer", pos="below", size="footnotesize", color="ink")
    # the caption
    c.text((4.7, 3.3), "the same drops of acid, two very different results", pos="center", size="footnotesize",
           color="ink")
    # the drop of blood below
    c.circle((9.1, 1.5), 0.4, color="ink", width=0.9, fill="accent")
    c.polygon([(9.1, 2.3), (8.85, 1.6), (9.35, 1.6)], color="ink", width=0.9, fill="accent")
    c.text((9.1, 1.45), "pH 7.4", pos="center", size="scriptsize", color="ink")
    c.text((9.1, 0.8), "blood", pos="below", size="footnotesize", color="mutedtext")

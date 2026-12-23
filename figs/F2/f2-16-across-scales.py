"""F2, Chapter 16, fig:across-scales. The great redox loop of the living world: photosynthesis lifts electrons with
sunlight, respiration lets them fall and lives on the energy."""

from _f2_16 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-16-across-scales", size=(w(1), 3.2), aspect="auto",
        alt="A tall loop between two levels. At the bottom, a box of low-energy matter, carbon dioxide and water. At"
            " the top, a box of high-energy matter, sugar and oxygen. On the left an upward arrow is labelled"
            " photosynthesis, and a sun above it feeds the arrow; the label reads sunlight lifts electrons uphill. On"
            " the right a downward arrow is labelled respiration; the label reads the electrons fall back to oxygen"
            " and the energy powers life. The two arrows and two boxes make one closed loop.")
def across_scales(c):
    # the two energy levels
    c.rounded_rect(2.6, 0.5, 7.0, 1.4, 0.1, color="ink", width=1.1, fill="light")
    c.text((4.8, 0.95), r"\mathrm{CO_2} + \mathrm{H_2O}", pos="center", size="footnotesize", color="ink", math=True)
    c.text((4.8, 0.3), "low energy", pos="below", size="footnotesize", color="mutedtext")

    c.rounded_rect(2.6, 4.3, 7.0, 5.2, 0.1, color="ink", width=1.1, fill="light")
    c.text((4.8, 4.75), r"\text{sugar} + \mathrm{O_2}", pos="center", size="footnotesize", color="ink", math=True)
    c.text((4.8, 5.4), "high energy", pos="above", size="footnotesize", color="mutedtext")

    # photosynthesis lifts, on the left
    c.arrow((2.2, 1.5), (2.2, 4.2), color="accent", width=1.4)
    c.text((2.0, 2.85), "photosynthesis", pos="left", size="footnotesize", color="accent")
    c.text((2.0, 2.5), "sunlight lifts", pos="left", size="footnotesize", color="mutedtext")
    c.text((2.0, 2.2), "electrons", pos="left", size="footnotesize", color="mutedtext")
    # a small sun
    sx, sy = 1.2, 5.0
    c.circle((sx, sy), 0.28, color="accent", width=1.0, fill="light")
    for a in range(8):
        import math
        ang = a * math.pi / 4
        c.path([(sx + 0.34 * math.cos(ang), sy + 0.34 * math.sin(ang)),
                (sx + 0.52 * math.cos(ang), sy + 0.52 * math.sin(ang))], color="accent", width=0.8)
    c.path([(sx + 0.3, sy - 0.3), (2.1, 3.6)], color="accent", width=0.8, dash="dashed")

    # respiration drops, on the right
    c.arrow((7.4, 4.2), (7.4, 1.5), color="muted", width=1.4)
    c.text((7.6, 2.85), "respiration", pos="right", size="footnotesize", color="ink")
    c.text((7.6, 2.5), "electrons fall", pos="right", size="footnotesize", color="mutedtext")
    c.text((7.6, 2.2), "to oxygen", pos="right", size="footnotesize", color="mutedtext")

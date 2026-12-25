"""F1, Chapter 14, fig:carbon. Why life is weighed as carbon: three stacked bars for one organism, wet mass, dry

mass and carbon, each shorter than the last, so that a tree, a fish and a bacterium can be added on one scale.
"""

from _f1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-14-carbon", size=(w(0.9), 2.3), aspect="auto",
        alt="Three bars for the same organism, each shorter than the last. The top bar, wet mass, is longest and"
            " shaded mostly as water with a thin solid part at the left. The middle bar, dry mass, is the solid"
            " part alone, about a fifth as long. The bottom bar, carbon, is about half the dry bar. Arrows link"
            " them, labelled drive off the water and then keep only the carbon. A caption reads biomass is weighed"
            " as carbon so a tree, a fish and a bacterium can be added on one scale.")
def carbon(c):
    x0 = 3.2
    full = 9.0
    bars = [("wet mass", 1.0, 5.4), ("dry mass", 0.2, 3.4), ("carbon", 0.1, 1.4)]
    h = 0.75
    for name, frac, y in bars:
        c.rounded_rect(x0, y - h / 2, x0 + full * frac, y + h / 2, 0.06, color="ink", width=1.0, fill="white")
        c.text((x0 - 0.3, y), name, pos="left", size="footnotesize")
    # Wet mass split into a solid part and a water part.
    c.rounded_rect(x0, 5.4 - h / 2, x0 + full * 0.2, 5.4 + h / 2, 0.06, color="ink", width=1.0,
                   fill=tint("ink", 0.85))
    c.text((x0 + full * 0.58, 5.4), "water", pos="center", size="footnotesize", color="mutedtext")
    c.text((x0 + full * 0.1, 5.4 + 0.72), "solid", pos="center", size="footnotesize", color="mutedtext")
    # Carbon shaded in the dry bar.
    c.rounded_rect(x0, 1.4 - h / 2, x0 + full * 0.1, 1.4 + h / 2, 0.06, color="ink", width=1.0,
                   fill=tint("ink", 0.7))
    # Arrows between the bars.
    c.path([(x0 + 0.4, 5.4 - h / 2 - 0.1), (x0 + 0.4, 3.4 + h / 2 + 0.1)], color="muted", width=0.9, arrow="->")
    c.text((x0 + 0.6, 4.4), "drive off the water", pos="right", size="footnotesize", color="mutedtext")
    c.path([(x0 + 0.4, 3.4 - h / 2 - 0.1), (x0 + 0.4, 1.4 + h / 2 + 0.1)], color="muted", width=0.9, arrow="->")
    c.text((x0 + 0.6, 2.4), "keep only the carbon", pos="right", size="footnotesize", color="mutedtext")

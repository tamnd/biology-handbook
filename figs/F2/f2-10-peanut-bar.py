"""F2, Chapter 10, fig:peanut-bar. The measured energy per gram against the food label."""

from _f2_10 import CODE, w  # noqa: F401
from bhb.figlib import figure

SCALE = 0.11   # units of height per kJ/g


@figure("f2-10-peanut-bar", size=(w(0.7), 3.0), aspect="auto",
        alt="A bar chart of energy per gram in kilojoules, with two bars. The left bar, measured by burning under a"
            " can, reaches about 21. The right bar, the food label value, reaches about 24. The measured bar is a"
            " little shorter than the label bar. A bracket between the tops of the two bars is marked heat that"
            " escaped.")
def peanut_bar(c):
    base = 0.5
    c.arrow((1.0, base), (1.0, base + 28 * SCALE + 0.2), color="ink", width=0.8)
    c.text((0.9, base + 28 * SCALE + 0.2), "kJ/g", pos="left", size="footnotesize", color="ink")
    for v in (0, 10, 20):
        y = base + v * SCALE
        c.segment((0.9, y), (1.0, y), color="ink", width=0.7)
        c.label((0.88, y), str(v), pos="left", size="footnotesize", color="ink", math=False, tick=True)
    # bars
    measured, label = 21, 24
    c.rounded_rect(1.5, base, 2.3, base + measured * SCALE, 0.03, color="ink", width=0.8, fill="muted")
    c.rounded_rect(3.0, base, 3.8, base + label * SCALE, 0.03, color="ink", width=0.8, fill="muted")
    c.text((1.9, base - 0.22), "measured", pos="center", size="footnotesize", color="ink")
    c.text((3.4, base - 0.22), "label", pos="center", size="footnotesize", color="ink")
    c.text((1.9, base + measured * SCALE + 0.18), "21", pos="center", size="footnotesize", color="mutedtext")
    c.text((3.4, base + label * SCALE + 0.18), "24", pos="center", size="footnotesize", color="mutedtext")
    # bracket for the gap
    c.brace((2.3, base + label * SCALE), (2.3, base + measured * SCALE), color="accent", math=False)
    c.text((2.65, base + 22.5 * SCALE), "heat that escaped", pos="right", size="footnotesize", color="accent")

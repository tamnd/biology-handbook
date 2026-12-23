"""G1, Chapter 3, fig:chisq-worked. Mendel's four-class count beside the numbers 9:3:3:1 predicts. In each class the
observed and expected bars are nearly level, so the chi-square is small: 0.47 on three degrees of freedom.
"""

from _g1_03 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint


CLASSES = [
    ("round", "yellow", 315, 312.75),
    ("round", "green", 108, 104.25),
    ("wrinkled", "yellow", 101, 104.25),
    ("wrinkled", "green", 32, 34.75),
]
SCALE = 4.4 / 315.0
BASE = 0.0


@figure("g1-03-chisq-worked", size=(w(0.95), 3.1), aspect="auto",
        alt="A grouped bar chart with four class labels along the bottom: round yellow, round green, wrinkled yellow,"
            " wrinkled green. For each class two bars stand side by side, the observed count and the expected number."
            " Round yellow: 315 observed against 312.75 expected, nearly equal and much the tallest pair. Round green:"
            " 108 against 104.25. Wrinkled yellow: 101 against 104.25. Wrinkled green: 32 against 34.75, the shortest"
            " pair. In every class the two bars are almost the same height, with the observed bar in the accent colour"
            " and the expected bar in grey. A note reads observed and expected are close in every class, chi-square"
            " 0.47 on 3 degrees of freedom.")
def chisq_worked(c):
    group = 2.6
    for i, (shape, colour, obs, exp) in enumerate(CLASSES):
        x0 = 1.0 + i * group
        bar(c, x0, BASE, BASE + obs * SCALE, 0.7, fill=tint("accent", 0.55), edge="ink")
        bar(c, x0 + 0.85, BASE, BASE + exp * SCALE, 0.7, fill=tint("ink", 0.2), edge="ink")
        c.text((x0, BASE + obs * SCALE), str(obs), pos="above", size="footnotesize", color="mutedtext")
        c.text((x0 + 0.85, BASE + exp * SCALE), f"{exp:g}", pos="above", size="footnotesize", color="mutedtext")
        c.text((x0 + 0.42, BASE - 0.1), shape, pos="below", size="footnotesize")
        c.text((x0 + 0.42, BASE - 0.5), colour, pos="below", size="footnotesize", color="mutedtext")
    c.segment((0.3, BASE), (1.0 + 3 * group + 1.3, BASE), color="ink", width=1.0)
    # legend
    xl = 6.5
    bar(c, xl, 4.7, 5.0, 0.4, fill=tint("accent", 0.55), edge="ink")
    c.text((xl + 0.3, 4.85), "observed", pos="right", size="footnotesize")
    bar(c, xl, 4.1, 4.4, 0.4, fill=tint("ink", 0.2), edge="ink")
    c.text((xl + 0.3, 4.25), "expected", pos="right", size="footnotesize")
    c.text((5.3, -0.95), "close in every class: chi-square 0.47 on 3 degrees of freedom", pos="center",
           size="footnotesize", color="mutedtext")

"""F2, Chapter 14, fig:ph-scale. The pH scale with common solutions and the ten-times step."""

from _f2_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 0, 14
X0, X1 = 0.8, 11.2

SOLUTIONS = [
    (2, "stomach acid", "below"),
    (2.4, "lemon juice", "above"),
    (3, "vinegar", "below"),
    (5, "black coffee", "above"),
    (7, "pure water", "below"),
    (7.4, "blood", "above"),
    (9, "baking soda", "below"),
    (11, "ammonia", "above"),
]


def X(ph):
    return X0 + (ph - LO) / (HI - LO) * (X1 - X0)


@figure("f2-14-ph-scale", size=(w(1.0), 2.6), aspect="auto",
        alt="A horizontal pH scale running from 0 on the left to 14 on the right, with every whole number marked. The"
            " left end is labelled acidic and the right end basic, with neutral marked at 7 in the middle. Common"
            " solutions sit at their pH: stomach acid near 2, lemon juice near 2, vinegar near 3, black coffee near 5,"
            " pure water at 7, blood at 7.4, baking soda solution near 9, and household ammonia near 11. Below the"
            " scale a note reads each step of one pH unit is a ten times change in hydrogen ions.")
def ph_scale(c):
    y = 1.5
    c.path([(X0, y), (X1, y)], color="ink", width=1.2)
    for ph in range(0, 15):
        c.tick((X(ph), y), (0, 1), length=3.0)
        c.label((X(ph), y), str(ph), pos="below", size="footnotesize", color="mutedtext", tick=True)
    c.text((X0, y + 0.95), "acidic", pos="center", size="footnotesize", color="accent")
    c.text((X(7), y + 0.95), "neutral", pos="center", size="footnotesize", color="ink")
    c.text((X1, y + 0.95), "basic", pos="center", size="footnotesize", color="muted")
    for ph, name, side in SOLUTIONS:
        col = "accent" if ph < 7 else ("ink" if ph == 7 else "muted")
        c.point((X(ph), y), color=col, r=1.7)
        dy = 0.55 if side == "above" else -0.55
        c.segment((X(ph), y), (X(ph), y + dy * 0.5), color=col, width=0.6)
        c.text((X(ph), y + dy), name, pos="center", size="footnotesize", color=col)
    c.text((X(7), 0.25), "each step of one pH unit is a ten times change in hydrogen ions",
           pos="center", size="footnotesize", color="mutedtext")

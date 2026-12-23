"""F2, Chapter 13, fig:chapter-map. The five stops of the chapter."""

from _f2_13 import CODE, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.1, "Nothing seems\nto change"),
    (3.3, "The equilibrium\nconstant"),
    (5.5, "The reaction\nquotient"),
    (7.7, "The reply\nto a change"),
    (9.9, "Equilibrium\nin the body"),
]


@figure("f2-13-chapter-map", size=(w(0.9), 2.3), aspect="auto",
        alt="A path with five stops, left to right. Nothing seems to change, a flask with arrows running both ways"
            " inside it. The equilibrium constant, the letter K above a fraction of products over reactants. The"
            " reaction quotient, a number line with Q on it and an arrow towards K. The reply to a change, a balance"
            " beam tipped by a hand. Equilibrium in the body, a red blood cell between a lung and a muscle. The last"
            " stop is drawn a little larger.")
def chapter_map(c):
    y = 1.15
    c.path([(0.5, y), (10.5, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 4 else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.3), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.05, y), (STOPS[i + 1][0] - 0.55, y), color="muted", width=0.8)
    # stop 1: a flask with two-way arrows
    c.arrow((0.92, y + 0.14), (1.28, y + 0.14), color="accent", width=0.7)
    c.arrow((1.28, y - 0.1), (0.92, y - 0.1), color="muted", width=0.7)
    # stop 2: K over a fraction
    c.text((3.3, y + 0.17), "K", pos="center", size="footnotesize", color="accent")
    c.path([(3.12, y - 0.04), (3.48, y - 0.04)], color="muted", width=0.6)
    c.text((3.3, y - 0.2), "P", pos="center", size="scriptsize", color="mutedtext")
    # stop 3: number line with Q to K
    c.path([(5.22, y - 0.04), (5.78, y - 0.04)], color="muted", width=0.7)
    c.point((5.35, y - 0.04), color="ink", r=1.2)
    c.arrow((5.4, y + 0.12), (5.7, y + 0.12), color="accent", width=0.7)
    # stop 4: a tipped balance beam
    c.path([(7.4, y + 0.16), (8.0, y - 0.08)], color="ink", width=0.8)
    c.point((7.7, y + 0.04), color="ink", r=1.2)
    # stop 5: a red cell between lung and muscle
    c.circle((9.9, y + 0.02), 0.16, color="accent", width=0.8)
    c.circle((9.6, y + 0.04), 0.1, color="muted", width=0.6)
    c.polygon([(10.12, y - 0.08), (10.3, y - 0.08), (10.21, y + 0.12)], color="muted", width=0.6)

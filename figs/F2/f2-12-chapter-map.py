"""F2, Chapter 12, fig:chapter-map. The six stops of the chapter."""

from _f2_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.0, "How fast a\nreaction goes"),
    (2.9, "The rate\nlaw"),
    (4.8, "The\nhalf-life"),
    (6.7, "The energy\nbarrier"),
    (8.6, "What a\ncatalyst does"),
    (10.5, "Enzymes, the\nfastest catalysts"),
]


@figure("f2-12-chapter-map", size=(w(0.9), 2.4), aspect="auto",
        alt="A path with six stops, left to right, each with a small icon. How fast a reaction goes, a falling curve"
            " of concentration against time. The rate law, the equation rate equals k times concentration. The"
            " half-life, a curve that halves in equal steps. The energy barrier, a hill between reactants and"
            " products. What a catalyst does, the same hill made lower. Enzymes, the fastest catalysts, a folded"
            " protein holding a small molecule. The last two stops are drawn a little larger.")
def chapter_map(c):
    y = 1.2
    c.path([(0.4, y), (11.1, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.44 if i < 4 else 0.56
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.32), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - 0.6, y), color="muted", width=0.8)
    # icons
    c.curve([(0.78, y + 0.22), (0.95, y - 0.02), (1.22, y - 0.16)], color="accent", width=0.9)  # falling curve
    c.text((2.9, y + 0.02), "k[A]", pos="center", size="scriptsize", color="accent")            # rate law
    # half-life: a small step-down curve
    c.curve([(4.55, y + 0.2), (4.8, y - 0.05), (5.1, y - 0.15)], color="accent", width=0.8)
    # energy barrier: a hill
    c.curve([(6.35, y - 0.18), (6.7, y + 0.22), (7.05, y - 0.18)], color="accent", width=0.9)
    # catalyst: a lower hill
    c.curve([(8.25, y - 0.18), (8.6, y + 0.02), (8.95, y - 0.18)], color="accent", width=0.9)
    # enzyme: a blob holding a dot
    c.circle((10.5, y + 0.02), 0.22, color="ink", width=0.8, fill="white")
    c.point((10.5, y + 0.18), color="accent", r=1.6)

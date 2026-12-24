"""F3, Chapter 16, fig:chapter-map. The seven stops of the chapter."""

from _f3_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.0, "Four questions"),
    (3.0, "Mass"),
    (5.0, "Infrared"),
    (7.0, "Nuclear magnetic\nresonance"),
    (9.0, "Chromatography"),
    (11.1, "A worked case"),
    (13.3, "In biology"),
]

ALT = ("A path with seven stops, left to right. Four questions, a vial with a question mark. Mass, a tall line and a"
       " far line on a mass axis. Infrared, a trace with a sharp dip. Nuclear magnetic resonance, a triplet and a"
       " quartet of peaks. Chromatography, a column with coloured bands. A worked case, four small charts joined to"
       " one drawn structure. In biology, a protein and a scatter of metabolite dots. The worked case is drawn a"
       " little larger.")


@figure("f3-16-chapter-map", size=(w(0.95), 2.6), aspect="auto", alt=ALT)
def chapter_map(c):
    y = 1.4
    c.path([(0.4, y), (14.0, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.44 if i != 5 else 0.56
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.32), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - r - 0.08, y), color="muted", width=0.8)
    # stop 1: a vial with a question mark
    c.rounded_rect(0.9, y - 0.22, 1.1, y + 0.22, 0.06, color="ink", width=0.7)
    c.text((1.0, y), "?", pos="center", size="scriptsize", color="accent")
    # stop 2: a tall line and a far line
    c.segment((2.85, y - 0.2), (2.85, y + 0.22), color="ink", width=1.2)
    c.segment((3.2, y - 0.2), (3.2, y + 0.02), color="ink", width=1.2)
    c.segment((2.75, y - 0.2), (3.3, y - 0.2), color="muted", width=0.5)
    # stop 3: a trace with a sharp dip
    c.path([(4.7, y + 0.18), (4.95, y + 0.18), (5.0, y - 0.18), (5.05, y + 0.18), (5.3, y + 0.18)],
           color="ink", width=0.9)
    # stop 4: a triplet and a quartet
    for dx in (-0.26, -0.2, -0.14):
        c.segment((7.0 + dx, y - 0.18), (7.0 + dx, y + 0.12), color="ink", width=0.8)
    for dx in (0.1, 0.16, 0.22, 0.28):
        c.segment((7.0 + dx, y - 0.18), (7.0 + dx, y + 0.18), color="ink", width=0.8)
    # stop 5: a column with coloured bands
    c.path([(8.82, y + 0.24), (8.82, y - 0.24), (9.18, y - 0.24), (9.18, y + 0.24)], color="muted", width=0.8)
    for yy, col in ((y - 0.12, "plastid"), (y + 0.02, "rna"), (y + 0.16, "accent")):
        c.circle((9.0, yy), 0.06, color=col, width=0.8, fill=col)
    # stop 6 (larger): four small charts joined to one structure
    for dx, dy in ((-0.3, 0.2), (0.3, 0.2), (-0.3, -0.2), (0.3, -0.2)):
        c.rounded_rect(11.1 + dx - 0.12, y + dy - 0.09, 11.1 + dx + 0.12, y + dy + 0.09, 0.03,
                       color="muted", width=0.6)
    for dx, dy in ((-0.3, 0.2), (0.3, 0.2), (-0.3, -0.2), (0.3, -0.2)):
        c.segment((11.1 + dx + (0.1 if dx < 0 else -0.1), y + dy), (11.1, y), color="light", width=0.5)
    c.circle((11.1, y), 0.08, color="accent", width=0.9)
    # stop 7: a protein chain and a scatter of metabolite dots
    c.spline([(13.05, y + 0.12), (13.2, y - 0.06), (13.35, y + 0.1), (13.5, y - 0.05)],
             color="protein", width=1.0)
    for px, py in ((13.15, y - 0.2), (13.35, y - 0.22), (13.5, y - 0.15), (13.25, y + 0.22)):
        c.circle((px, py), 0.03, color="signal", width=0.6, fill="signal")

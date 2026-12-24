"""F3, Chapter 15, fig:chapter-map. The six stops of the chapter."""

from _f3_15 import w
from bhb.figlib import figure

ALT = "A path with six stops, left to right. The plan, a single unit joining to a chain with a water molecule leaving. Carbohydrates, two sugar rings joined through an oxygen. Lipids, a fatty acid tail and an ester, with a short bilayer drawn beside it. Proteins, two amino acids joined at a carbon-to-nitrogen bond. Nucleic acids, a sugar-phosphate backbone with two bases. The last stop, the four families on one small table. Each stop is labelled, and the plan at the start is drawn a little larger."

STOPS = [
    (1.0, "The plan"),
    (3.0, "Carbohydrates"),
    (5.0, "Lipids"),
    (7.0, "Proteins"),
    (9.0, "Nucleic acids"),
    (11.0, "Four families"),
]


@figure("f3-15-chapter-map", size=(w(0.95), 2.5), aspect="auto", alt=ALT)
def chapter_map(c):
    y = 1.4
    c.path([(0.4, y), (11.7, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.52 if i == 0 else 0.42
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.32), label, pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - r - 0.08, y), color="muted", width=0.8)
    # stop 1: a unit joining a chain, water leaving
    c.circle((0.85, y), 0.09, color="accent", width=0.7, fill="white")
    c.segment((0.94, y), (1.15, y), color="ink", width=0.7)
    c.circle((1.24, y), 0.09, color="accent", width=0.7, fill="white")
    c.label((1.0, y + 0.3), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="mutedtext")
    # stop 2: two sugar rings through an O
    import math
    for cx in (2.78, 3.22):
        pts = [(cx + 0.14 * math.cos(math.radians(90 + 60 * k)),
                y + 0.14 * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
        c.polygon(pts, color="ink", width=0.7)
    c.label((3.0, y + 0.02), r"\mathrm{O}", pos="center", size="scriptsize", color="accent")
    # stop 3: a tail and an ester, a short bilayer beside
    c.spline([(4.7, y), (4.85, y + 0.12), (5.0, y - 0.12), (5.15, y + 0.12)], color="ink", width=0.7)
    for dx in (-0.12, 0.12):
        c.segment((5.0 + dx, y - 0.22), (5.0 + dx, y - 0.34), color="muted", width=0.6)
        c.point((5.0 + dx, y - 0.2), color="accent", r=1.2)
    # stop 4: two amino acids, a C-N bond
    c.label((6.8, y), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    c.segment((6.9, y), (7.1, y), color="accent", width=0.8)
    c.label((7.2, y), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    # stop 5: a backbone with two bases
    c.segment((9.0, y + 0.2), (9.0, y - 0.2), color="ink", width=0.8)
    for yy in (y + 0.12, y - 0.12):
        c.circle((9.0, yy), 0.06, color="accent", width=0.6, fill="white")
        c.segment((9.06, yy), (9.22, yy), color="accent", width=0.6)
    # stop 6: a small 2x2 table
    c.rounded_rect(10.72, y - 0.22, 11.28, y + 0.22, 0.04, color="ink", width=0.7)
    c.segment((11.0, y - 0.22), (11.0, y + 0.22), color="muted", width=0.5)
    c.segment((10.72, y), (11.28, y), color="muted", width=0.5)

"""F3, Chapter 11, fig:chapter-map. The six stops of the chapter."""

from _f3_11 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.0, "The acyl group\nand its family"),
    (3.0, "Four\nderivatives"),
    (5.1, "Add then\neliminate"),
    (7.1, "The ladder\nof donors"),
    (9.1, "Cutting\nwith water"),
    (11.1, "Acyl transfer\nin the cell"),
]

ALT = ("A path with six stops, left to right. The acyl group and its family, an acyl group with four partner groups"
       " fanning off it. Four derivatives, four small boxes for ester, amide, thioester and anhydride. Add then"
       " eliminate, a nucleophile arriving at a carbonyl and a group leaving. The ladder of donors, a staircase from"
       " anhydride down to amide. Cutting with water, a water molecule splitting a bond. Acyl transfer in the cell,"
       " a ring and a chain with a small enzyme. The last stop is drawn a little larger.")


@figure("f3-11-chapter-map", size=(w(0.95), 2.5), aspect="auto", alt=ALT)
def chapter_map(c):
    y = 1.3
    c.path([(0.4, y), (11.7, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 5 else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.34), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - r - 0.08, y), color="muted", width=0.8)
    # stop 1: an acyl group with partners fanning off
    double_bond(c, (1.0, y + 0.04), (1.0, y + 0.26), offset=0.03, color="accent", width=0.7)
    for a in (-0.18, 0.0, 0.18):
        c.path([(1.0, y + 0.04), (1.0 + a, y - 0.2)], color="muted", width=0.6)
    # stop 2: four small boxes
    for k, dx in enumerate((-0.18, 0.06)):
        for dy in (0.08, -0.14):
            c.polygon([(3.0 + dx, y + dy), (3.0 + dx + 0.12, y + dy), (3.0 + dx + 0.12, y + dy + 0.12),
                       (3.0 + dx, y + dy + 0.12)], color="ink", width=0.6)
    # stop 3: a nucleophile arriving at a carbonyl
    double_bond(c, (5.1, y + 0.04), (5.1, y + 0.26), offset=0.03, color="ink", width=0.7)
    c.arrow((5.1, y - 0.24), (5.1, y - 0.02), color="accent", width=0.7)
    # stop 4: a staircase
    c.path([(6.85, y + 0.22), (7.05, y + 0.22), (7.05, y + 0.02), (7.25, y + 0.02), (7.25, y - 0.18),
            (7.45, y - 0.18)], color="ink", width=0.7)
    # stop 5: a water molecule splitting a bond
    c.label((9.1, y + 0.18), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="ink")
    c.path([(8.95, y - 0.12), (9.25, y - 0.12)], color="muted", width=0.7, dash="dashed")
    # stop 6: a ring and a chain
    c.circle((10.95, y + 0.04), 0.12, color="ink", width=0.7)
    c.path([(11.15, y + 0.04), (11.35, y + 0.14), (11.35, y - 0.06)], color="accent", width=0.7)

"""F3, Chapter 6, fig:chapter-map. The six stops of the chapter."""

from _f3_06 import CODE, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.0, "A salt-like\nmolecule"),
    (3.0, "Resonance spreads\na charge"),
    (5.1, "Why an acid gives\nup its proton"),
    (7.1, "The amine takes\na proton"),
    (9.1, "The charge of an\namino acid"),
    (11.1, "Charge at the\npH of the body"),
]

ALT = ("A path with six stops, left to right. A salt-like molecule, a crystal that behaves like a salt. Resonance"
       " spreads a charge, two drawings of the same ion linked by a double-headed arrow. Why an acid gives up its"
       " proton, a small proton leaving a group. The amine takes a proton, a nitrogen group catching a proton. The"
       " charge of an amino acid, a molecule with a plus and a minus end. Charge at the pH of the body, a pH ruler"
       " with a mark at 7. The last stop is drawn a little larger.")


@figure("f3-06-chapter-map", size=(w(0.95), 2.5), aspect="auto", alt=ALT)
def chapter_map(c):
    y = 1.3
    c.path([(0.4, y), (11.7, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 5 else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.32), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - r - 0.08, y), color="muted", width=0.8)
    # stop 1: a small crystal
    c.polygon([(0.86, y - 0.12), (1.14, y - 0.12), (1.14, y + 0.12), (0.86, y + 0.12)],
              color="ink", width=0.7, fill="light")
    # stop 2: two forms and a double-headed arrow
    c.point((2.8, y), color="ink", r=1.6)
    c.path([(2.9, y), (3.1, y)], color="accent", width=0.7, arrow="<->")
    c.point((3.2, y), color="ink", r=1.6)
    # stop 3: a proton leaving
    c.point((4.95, y - 0.02), color="ink", r=1.8)
    c.arrow((5.05, y + 0.12), (5.3, y + 0.18), color="accent", width=0.7)
    # stop 4: a nitrogen catching a proton
    c.label((6.98, y), r"\mathrm{N}", pos="center", size="scriptsize", color="ink")
    c.arrow((7.35, y + 0.18), (7.14, y + 0.08), color="accent", width=0.7)
    # stop 5: plus and minus ends
    c.label((8.92, y), r"+", pos="center", size="scriptsize", color="accent")
    c.label((9.3, y), r"-", pos="center", size="scriptsize", color="accent")
    # stop 6: a tiny pH ruler
    c.path([(10.84, y - 0.04), (11.36, y - 0.04)], color="ink", width=0.8)
    for tx in (10.88, 11.02, 11.1, 11.32):
        c.path([(tx, y - 0.04), (tx, y + 0.06)], color="muted", width=0.5)

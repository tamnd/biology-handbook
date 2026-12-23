"""F2, Chapter 11, fig:chapter-map. The six stops of the chapter."""

from _f2_11 import CODE, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.0, "By\nthemselves"),
    (2.9, "Counting\narrangements"),
    (4.8, "The second\nlaw"),
    (6.7, "Free\nenergy"),
    (8.6, "Paying for\na step"),
    (10.5, "Across\nscales"),
]


@figure("f2-11-chapter-map", size=(w(0.9), 2.3), aspect="auto",
        alt="A path with six stops, left to right. By themselves, a drop spreading in a glass. Counting"
            " arrangements, a box split in two with dots in both halves. The second law, an upward arrow marked"
            " total disorder only grows. Free energy, a balance weighing enthalpy against temperature times entropy."
            " Paying for a step, one downward arrow pulling a smaller upward arrow. Across scales, a ladder of free"
            " energy. The free energy and coupling stops are drawn a little larger.")
def chapter_map(c):
    y = 1.15
    c.path([(0.4, y), (11.1, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i not in (3, 4) else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.3), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.05, y), (STOPS[i + 1][0] - r - 0.1, y), color="muted", width=0.8)
    # tiny icons
    c.point((1.0, y + 0.02), color="muted", r=2.0)                                  # a drop
    c.segment((2.9, y - 0.16), (2.9, y + 0.16), color="muted", width=0.7)           # split box line
    c.point((2.75, y - 0.05), color="muted", r=1.6)
    c.point((3.05, y + 0.06), color="muted", r=1.6)
    c.arrow((4.8, y - 0.16), (4.8, y + 0.18), color="accent", width=0.8)            # disorder grows
    c.segment((6.5, y + 0.0), (6.9, y + 0.0), color="muted", width=0.7)             # balance beam
    c.arrow((8.6, y + 0.18), (8.6, y - 0.18), color="accent", width=0.8)            # downhill
    c.arrow((8.42, y - 0.12), (8.42, y + 0.1), color="muted", width=0.7)            # small uphill
    c.path([(10.3, y - 0.14), (10.3, y + 0.16), (10.7, y + 0.16)], color="muted", width=0.7)  # ladder

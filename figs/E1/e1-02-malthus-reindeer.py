"""E1, Chapter 2, fig:e1-02-malthus-reindeer. The two series of Malthus (1798), and the counts of the reindeer of
St Matthew Island (Klein 1968; Griffin 2004)."""

from _e1_02 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

COUNTS = [(1944, 29), (1957, 1350), (1963, 6000), (1966, 42)]
FACTOR = (6000 / 29) ** (1 / 19)
assert abs(FACTOR - 1.32) < 0.01


@figure("e1-02-malthus-reindeer", size=(w(1), 2.6), panels=2, cols=2, aspect="auto",
        alt="Two charts. The left chart shows Malthus's two series over six steps. Red dots for people go 1, 2, 4, 8, 16,"
            " 32, 64 and curve upward. Grey dots for food go 1, 2, 3, 4, 5, 6, 7 along a straight low line. The right"
            " chart shows the number of reindeer on St Matthew Island by year: 29 in 1944, 1350 in 1957, 6000 in 1963 and"
            " 42 in 1966. The line rises ever faster to the top in 1963 and then drops almost straight down.")
def malthus(a, b):
    frame(a, 0, 6.5, 0, 70, x="step", y="size (start = 1)", xticks=[0, 1, 2, 3, 4, 5, 6],
          yticks=[0, 20, 40, 60], grid=False, drop=0.24)
    a.path([(k / 10, 2 ** (k / 10)) for k in range(61)], color="accent", width=1.3)
    a.path([(0, 1), (6, 7)], color="muted", width=1.3)
    for k in range(7):
        a.point((k, 2 ** k), color="accent", r=2.4)
        a.point((k, 1 + k), color="muted", r=2.4)
    a.text((3.4, 42), "people", pos="center", size="footnotesize", color="accent")
    a.text((5.2, 14.5), "food", pos="center", size="footnotesize")
    a.caption = "the two series"
    frame(b, 1942, 1970, 0, 7000, x="year", y="reindeer", xticks=[1945, 1955, 1965],
          xticklabels=["1945", "1955", "1965"], yticks=[0, 2000, 4000, 6000],
          yticklabels=["0", "2000", "4000", "6000"], drop=0.24)
    r1, r2 = (1350 / 29) ** (1 / 13), (6000 / 1350) ** (1 / 6)
    b.path([(1944 + k / 4, 29 * r1 ** (k / 4)) for k in range(53)]
           + [(1957 + k / 4, 1350 * r2 ** (k / 4)) for k in range(1, 25)] + [(1966, 42)], color="accent", width=1.3)
    for p in COUNTS:
        b.point(p, color="accent", r=2.6)
    b.text((1946.6, 750), "29", pos="center", size="footnotesize")
    b.text((1952.8, 1500), "1350", pos="center", size="footnotesize")
    b.text((1960.3, 6450), "6000", pos="center", size="footnotesize")
    b.text((1968, 600), "42", pos="center", size="footnotesize")
    b.caption = "the reindeer"

"""F9, Chapter 10, fig:macon-timeline. The study of 1932 to 1972 with dated documents above the line [@tobin2022;
@adhocpanel1973; @senate1973] and the years in which penicillin became the usual treatment below it, drawn as a stretch
because the sources differ (1943 to 1953). Equal steps for equal years.
"""

from _f9_10 import CODE, axis, box, leader, w, words  # noqa: F401
from bhb.figlib import figure, tint


def at(year):
    """The place of a year on the line, in inches."""
    return (year - 1930) * 5.1 / 45


@figure("f9-10-macon-timeline", size=(w(1), 3.0), aspect="equal",
        alt="A time line from 1930 to 1975 with equal steps. A thick bar runs from 1932 to 1972 with the label, the "
            "study. Under the line a hatched bar from 1943 to 1953 reads: penicillin becomes the usual treatment. "
            "Dots with dates above the line: 1936 first report in a journal; 1950 a doctor of the study writes that "
            "it shortened lives; 1958 certificates and 25 dollars; 1969 a panel votes to go on; 1972 the newspapers, "
            "and the end.")
def macon_timeline(c):
    axis(c, 0, 5.29, at, range(1930, 1980, 10), range(1930, 1980, 10))
    box(c, at(1932), 0.05, at(1972), 0.3, fill=tint("accent", 0.8), color="accent", width=0.8)
    c.text((at(1941), 0.175), "the study", pos="center", size="footnotesize")
    for year, y, lines, pos in (
            (1936, 0.75, ["1936: first report", "in a journal"], "right"),
            (1950, 1.2, ["1950: a doctor of the study writes", "that it shortened lives"], "left"),
            (1958, 1.55, ["1958: certificates and 25 dollars"], "left"),
            (1969, 1.85, ["1969: a panel votes to go on"], "left"),
            (1972, 2.15, ["1972: the newspapers, and the end"], "left")):
        leader(c, at(year), y + 0.05, y0=0.3)
        words(c, at(year) + (0.03 if pos == "right" else -0.03), y, lines, pos=pos)
    x0, x1 = at(1943), at(1953)
    box(c, x0, -0.55, x1, -0.35, width=0.9)
    n = 9
    for k in range(n):
        a = x0 + (x1 - x0) * k / n
        c.segment((a, -0.55), (a + (x1 - x0) / n, -0.35), color="muted", width=0.7)
    c.text((x1 + 0.03, -0.45), "penicillin becomes the usual treatment", pos="right", size="footnotesize")

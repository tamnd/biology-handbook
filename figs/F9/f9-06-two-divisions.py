"""F9, Chapter 6, fig:f9-06-two-divisions. Deaths for each 100 births in the two divisions in Vienna, from the printed counts."""

from _f9_06 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

YEARS = list(range(1841, 1859))
FIRST = [7.81, 15.76, 8.95, 8.24, 6.90, 11.45, 5.04, 1.27, 2.67, 1.98, 1.79, 4.05, 2.23, 9.11, 5.41, 3.97, 2.94, 2.05]
SECOND = [3.52, 7.60, 5.99, 2.30, 2.04, 2.80, 0.97, 1.34, 2.58, 1.66, 3.56, 5.71, 1.93, 6.18, 5.92, 4.07, 2.19, 1.44]
assert len(YEARS) == len(FIRST) == len(SECOND) == 18
assert abs(100 * 459 / 4010 - FIRST[5]) < 0.01 and abs(100 * 45 / 3556 - FIRST[7]) < 0.01
assert abs(100 * 105 / 3754 - SECOND[5]) < 0.01 and abs(100 * 43 / 3219 - SECOND[7]) < 0.01
assert abs(100 * 181 / 4471 - FIRST[11]) < 0.01 and abs(100 * 192 / 3360 - SECOND[11]) < 0.01


@figure("f9-06-two-divisions", size=(w(1), 2.75), aspect="auto",
        alt="Deaths per 100 births, 1841 to 1858. The red line for the first division goes from 8 to 16 in 1842, stays"
            " between 7 and 11 until 1846, falls to 5 in 1847 and 1 in 1848, rises to 9 in 1854 and falls to 2. The black"
            " line for the second division stays between 1 and 8. Dashed lines mark 1847, washing begins, and 1849,"
            " Semmelweis leaves.")
def two_divisions(c):
    frame(c, 1840.5, 1858.5, 0, 16, x="year", y="deaths for each 100 births", drop=0.18, lift=0.1,
          xticks=[1842, 1846, 1850, 1854, 1858], yticks=[0, 4, 8, 12, 16])
    for x, t, y, s in ((1847.37, "washing begins", 14.9, -1), (1849.2, "Semmelweis leaves", 14.9, 1)):
        c.segment((x, 0), (x, 16), color="muted", width=1.0, dash="dashed")
        c.text((x + 0.15 * s, y), "\\strut " + t, pos="right" if s > 0 else "left", size="footnotesize")
    c.path(list(zip(YEARS, SECOND)), color="ink", width=1.5)
    c.path(list(zip(YEARS, FIRST)), color="accent", width=1.7)
    for x, a, b in zip(YEARS, FIRST, SECOND):
        c.point((x, b), color="ink", r=2.0)
        c.point((x, a), color="accent", r=2.0)
    c.text((1843.0, 12.9), "\\strut first division:", pos="right", size="footnotesize", color="accent")
    c.text((1843.0, 11.4), "\\strut students", pos="right", size="footnotesize", color="accent")
    c.text((1853.2, 11.6), "\\strut second division: midwives", pos="center", size="footnotesize", color="ink")
    c.segment((1852.0, 10.8), (1852.0, 6.1), color="muted", width=0.8)

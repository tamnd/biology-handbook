"""F9, Chapter 10, fig:consent-timeline. What was done to people (above the line) and the rules (below it), 1840 to 2030
[@sims1884; @adhocpanel1973; @harvardnmt; @pcsbi2011; @ghooi2011; @helsinki1964; @nra1974; @nagai2022]. Equal steps.
"""

from _f9_10 import CODE, axis, box, leader, w, words  # noqa: F401
from bhb.figlib import figure


def at(year):
    """The place of a year on the line, in inches."""
    return (year - 1840) * 5.2 / 190


@figure("f9-10-consent-timeline", size=(w(1), 3.0), aspect="equal",
        alt="A time line from 1840 to 2030 with equal steps. Above the line stand four bars for what was done to "
            "people: 1845 to 1849 Montgomery; 1932 to 1972 Macon County; 1939 to 1945 the camps; 1946 to 1948 "
            "Guatemala. A dot marks 1951, the cells of Henrietta Lacks. Below the line stand five dots for rules: 1931 "
            "German circular; 1947 Nuremberg Code; 1964 Declaration of Helsinki; 1974 law in the United States; 1979 "
            "Belmont Report. The first rule stands under the start of the bar for Macon County.")
def consent_timeline(c):
    axis(c, 0, 5.29, at, range(1850, 2030, 50), (1850, 1900, 2000))
    for a, b, y, text in ((1845, 1849, 0.2, "1845 to 1849 Montgomery"), (1932, 1972, 0.2, "1932 to 1972 Macon County"),
                          (1939, 1945, 0.5, "1939 to 1945 the camps"), (1946, 1948, 0.8, "1946 to 1948 Guatemala")):
        box(c, at(a), y - 0.07, at(b), y + 0.07, fill="accent", color="accent", width=0.6)
        words(c, at(b) + 0.03, y, text)
    c.point((at(1951), 1.1), color="accent", r=2.4)
    words(c, at(1951) + 0.05, 1.1, "1951 the cells of Henrietta Lacks")
    words(c, 0, 1.1, "what was done", color="accent")
    words(c, 0, -1.2, "the rules")
    for year, y, text, pos in ((1931, -0.45, "1931 German circular", "left"), (1947, -0.8, "1947 Nuremberg Code", "left"),
                               (1964, -1.2, "1964 Declaration of Helsinki", "right"),
                               (1974, -0.82, "1974 law in the United States", "right"),
                               (1979, -0.45, "1979 Belmont Report", "right")):
        leader(c, at(year), y - 0.05)
        words(c, at(year) + (0.03 if pos == "right" else -0.03), y, text, pos=pos)

"""F11, Chapter 11, fig:laboratories-holding. Laboratories known to hold the virus of smallpox at the end of each year
[@fenner1988, pages 1338 to 1341]."""

from _f11_11 import CODE, box, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure

COUNTS = {1977: 18, 1978: 13, 1979: 7, 1980: 6, 1981: 4, 1982: 3, 1983: 2}
BASE, UNIT, X0, STEP = 0.35, 2.0 / 18, 0.45, 0.61


@figure("f11-11-laboratories-holding", size=(w(0.92), 2.95), aspect="equal",
        alt="A bar chart of the laboratories known to hold smallpox virus at the end of each year from 1977 to 1983. "
            "The bars read 18, 13, 7, 6, 4, 3 and 2. A dashed line before the bar of 1978 is labelled Birmingham. A "
            "note reads: 75 in 1975.")
def holding(c):
    words(c, 0.0, 2.85, "laboratories with the virus, end of the year")
    for v in (0, 5, 10, 15):
        c.segment((X0 - 0.06, BASE + v * UNIT), (X0, BASE + v * UNIT), color="ink", width=0.8)
        words(c, X0 - 0.09, BASE + v * UNIT, str(v), pos="left")
    for k, (year, n) in enumerate(COUNTS.items()):
        x = X0 + STEP * (k + 0.5)
        box(c, x - 0.2, BASE, x + 0.2, BASE + n * UNIT, fill=tint("series4", 0.35))
        mid(c, x, BASE + n * UNIT + 0.11, str(n))
        mid(c, x, BASE - 0.15, str(year))
    c.segment((X0, BASE), (X0 + 7 * STEP, BASE), color="ink", width=1.0)
    c.segment((X0, BASE), (X0, BASE + 18.6 * UNIT), color="ink", width=1.0)
    x = X0 + STEP
    c.segment((x, BASE), (x, 2.6), color="ink", width=1.2, dash="dashed")
    words(c, x + 0.03, 2.5, "Birmingham")
    words(c, 3.05, 2.05, "75 in 1975")

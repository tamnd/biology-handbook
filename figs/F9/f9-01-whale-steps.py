"""F9, Chapter 1, fig:f9-01-whale-steps. From a statement of the hunters to a result, 3 to 7 May 1984 (Albert 2000)."""

from _f9_01 import CODE, GREY, WATER, bowhead, rect, w, waves, words  # noqa: F401
from bhb.figlib import figure

HEARD, SEEN = 130, 3
WD, GAP = 3.45, 0.68


@figure("f9-01-whale-steps", size=(w(1), 2.35), aspect="equal",
        alt="Four boxes joined by arrows. 1, the statement: a whale under closed ice. 2, the test: an eye above the ice and"
            " three hydrophones below it. 3, the count of 3 to 7 May 1984: 3 dots seen and 130 dots heard. 4, what"
            " followed: the count was corrected and the quota rose.")
def steps(c):
    c.view(0, 15.87, 0, 7.05)
    y0, y1 = 1.55, 6.1
    xs = [0.04 + k * (WD + GAP) for k in range(4)]
    heads = ["1 statement", "2 test", "3 count", "4 result"]
    feet = [["whales pass under", "the closed ice"], ["watch and listen", "at the same time"], ["3 seen, at least", "130 heard"],
            ["count corrected,", "quota raised"]]
    for k, x in enumerate(xs):
        c.rounded_rect(x, y0, x + WD, y1, 0.14, color="ink", fill="white", width=1.0)
        c.text((x + WD / 2, 6.6), "\\strut " + heads[k], pos="center", size="footnotesize", color="ink")
        words(c, x + WD / 2, 0.72, feet[k], 0.52)
        if k:
            c.arrow((x - GAP + 0.08, 3.8), (x - 0.08, 3.8), color="accent", width=1.5)
    x = xs[0]
    rect(c, x + 0.15, 1.75, x + WD - 0.15, 4.75, fill=WATER, color="muted", width=0.5)
    rect(c, x + 0.15, 4.4, x + WD - 0.15, 5.0, fill="white")
    bowhead(c, x + 1.8, 3.2, 0.25)
    x = xs[1]
    rect(c, x + 0.15, 1.75, x + WD - 0.15, 3.95, fill=WATER, color="muted", width=0.5)
    rect(c, x + 0.15, 3.7, x + WD - 0.15, 4.2, fill="white")
    m = x + WD / 2
    c.spline([(m - 0.6, 5.15), (m, 5.52), (m + 0.6, 5.15), (m, 4.78)], closed=True, fill="white", width=1.1)
    c.circle((m, 5.15), 0.21, color="ink", fill="ink", width=0.6)
    for u in (-1.05, 0, 1.05):
        c.segment((m + u, 3.7), (m + u, 2.75), color="ink", width=0.9)
        c.rounded_rect(m + u - 0.13, 2.2, m + u + 0.13, 2.78, 0.08, color="ink", fill="accent", width=0.8)
        for r in (0.38, 0.6):
            for s in (0, 180):
                c.arc((m + u, 2.5), r * 0.72, s - 38, s + 38, color="ink", width=0.6)
    x = xs[2]
    for k in range(SEEN):
        c.circle((x + WD / 2 - 0.23 + 0.23 * k, 5.45), 0.085, color="accent", fill="accent", width=0.4)
    n = 0
    for j in range(10):
        for i in range(13):
            c.circle((x + WD / 2 - 6 * 0.235 + 0.235 * i, 4.65 - 0.285 * j), 0.075, color="ink", fill=GREY, width=0.5)
            n += 1
    assert n == HEARD
    c.segment((x + 0.3, 5.05), (x + WD - 0.3, 5.05), color="muted", width=0.8)
    x = xs[3]
    rect(c, x + 0.55, 2.0, x + 1.25, 2.85, fill=GREY)
    rect(c, x + 2.2, 2.0, x + 2.9, 5.0, fill="accent")
    c.segment((x + 0.3, 2.0), (x + WD - 0.3, 2.0), color="ink", width=1.0)
    c.arrow((x + 0.95, 3.15), (x + 2.0, 4.6), color="ink", width=1.2)

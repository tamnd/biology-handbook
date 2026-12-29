"""F9, Chapter 12, fig:f9-12-reports-timeline (01-what-onesimus-told.md). The first written records of variolation that historians trust."""

from _f9_12 import RED, rect, say, w
from bhb.figlib import figure

W, H = w(1), 2.55
Y = 1.02
# year, words, height of the words, side of the words
DOTS = [(1714, ["Constantinople,", "a print, 1714"], 1.52, -1), (1716, ["Onesimus in", "Mather's letter, 1716"], 2.02, -1), (1721, ["Boston and", "London, 1721"], 2.32, 1), (1731, ["Bengal, India,", "1731"], 1.82, 1)]


def X(year):
    return 0.30 + (year - 1550) * 0.0187


@figure("f9-12-reports-timeline", size=(W, H), aspect="equal",
        alt="A time axis from 1550 to 1800 with equal steps of 50 years. A short bar at 1567 to 1572 is marked Anhui, China. Dots follow: Timonius, Constantinople, printed "
        "1714; Mather's letter about Onesimus, 1716; Boston and London, 1721; Bengal, India, 1731; and Jenner's cowpox, 1796, drawn as an open dot because it is another "
        "method.")
def reports_timeline(c):
    c.view(0, W, 0, H)
    c.arrow((0.18, Y), (W - 0.02, Y), color="ink", width=1.2)
    for year in range(1550, 1801, 50):
        c.segment((X(year), Y - 0.05), (X(year), Y + 0.05), color="ink", width=1.1)
        say(c, X(year), Y - 0.18, str(year))
    rect(c, X(1567), Y - 0.075, X(1572), Y + 0.075, fill="accent", color="ink", width=0.8)
    mid = X(1569.5)
    c.segment((mid, Y + 0.09), (mid, 1.36), color="muted", width=0.8)
    say(c, 0.30, 1.66, "Anhui, China,", pos="right")
    say(c, 0.30, 1.49, "1567 to 1572", pos="right")
    for year, words, v, side in DOTS:
        x = X(year)
        c.path([(x, Y + 0.05), (x, v - 0.08), (x + 0.08 * side, v - 0.08)], color="muted", width=0.8)
        for k, t in enumerate(words):
            say(c, x + 0.12 * side, v - 0.17 * k, t, pos="right" if side > 0 else "left")
        c.circle((x, Y), 0.05, fill="accent", color="ink", width=0.8)
    x = X(1796)
    c.path([(x - 0.02, Y - 0.05), (x - 0.24, 0.58)], color="muted", width=0.8)
    c.circle((x, Y), 0.05, fill="white", color="ink", width=1.0)
    say(c, W - 0.10, 0.48, "Jenner tries cowpox, 1796:", pos="left")
    say(c, W - 0.10, 0.31, "another method", pos="left")

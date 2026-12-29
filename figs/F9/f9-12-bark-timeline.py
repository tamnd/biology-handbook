"""F9, Chapter 12, fig:f9-12-bark-timeline (03-the-bark-from-the-andes.md). Four centuries of one bark."""

from _f9_12 import GREY, PALE, SHADE, rect, say, w
from bhb.figlib import figure

W, H = w(1), 3.1
Y = 1.12
DOTS = [(1631, ["Lima to Rome, 1631"], 2.88, 1), (1638, ["Calancha's book, 1638"], 2.52, 1), (1653, ["doubts of", "Chifletius, 1653"], 2.16, 1),
        (1820, ["pure quinine,", "1820"], 1.62, -1), (1867, ["four substances,", "1866 to 1868"], 2.20, -1), (1865, ["seeds for Java,", "1860s"], 2.74, -1),
        (1913, ["bureau in", "Amsterdam, 1913"], 2.52, 1), (1945, ["chloroquine,", "1940s"], 1.80, 1)]


def X(year):
    return 0.26 + (year - 1600) * 0.0117


@figure("f9-12-bark-timeline", size=(W, H), aspect="equal",
        alt="A time axis from 1600 to 2000 with equal steps of 50 years. Dots: bark sent from Lima to Rome, 1631; Calancha's book, 1638; doubts of Chifletius, 1653; quinine "
        "made pure, 1820; four substances compared, 1866 to 1868; seeds to Java, 1860s; bureau in Amsterdam, 1913; chloroquine, 1940s. Two bars under the axis show where "
        "most bark came from: the Andes until about 1890, then Java.")
def bark_timeline(c):
    c.view(0, W, 0, H)
    c.arrow((0.14, Y), (W - 0.02, Y), color="ink", width=1.2)
    for year in range(1600, 2001, 50):
        c.segment((X(year), Y - 0.05), (X(year), Y + 0.05), color="ink", width=1.1)
        say(c, X(year), Y - 0.18, str(year))
    for year, words, v, side in DOTS:
        x = X(year)
        c.path([(x, Y + 0.05), (x, v), (x + 0.07 * side, v)], color="muted", width=0.8)
        for k, t in enumerate(words):
            say(c, x + 0.10 * side, v - 0.17 * k, t, pos="right" if side > 0 else "left")
        c.circle((x, Y), 0.045, fill="accent", color="ink", width=0.8)
    say(c, 0.14, 0.62, "Where most bark came from", pos="right")
    rect(c, X(1631), 0.20, X(1890), 0.44, fill=PALE, color="ink", width=0.8)
    say(c, X(1760), 0.32, "the Andes")
    rect(c, X(1890), 0.20, X(1940), 0.44, fill=SHADE, color="ink", width=0.8)
    say(c, X(1915), 0.32, "Java")
    say(c, X(1890), 0.09, "about 1890")

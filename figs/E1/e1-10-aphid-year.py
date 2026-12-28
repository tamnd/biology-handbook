"""E1, Chapter 10, fig:e1-10-aphid-year (01-lives-without-males.md). One year of an aphid: many generations of
daughters, then one with males. Our own drawing."""

from _e1_10 import CODE, PALE, aphid, oval, sheet, sign, w, words  # noqa: F401
from bhb.figlib import figure

MONTHS = ["Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec", "Jan", "Feb"]
X0, STEP = 0.45, 0.985
BASE, TOP = 0.75, 1.3


def month(k):
    """The left end of the month with the number k."""
    return X0 + STEP * k


def egg(c, x, y, a=0.17, b=0.11, turn=0.0):
    c.spline(oval(x, y, a, b, turn), color="ink", width=0.8, closed=True, fill="ink")


@figure("e1-10-aphid-year", size=(w(0.95), 7.0 / 2.54), aspect="equal",
        alt="A band of twelve months from March to February. At the left, in March, an oval egg hatches into one "
            "aphid, the first mother. From April to September rows of aphids stand above the band, first three, "
            "then six, all marked as females, with the words daughters without males, 10 to 30 generations. In "
            "October and November one female and one male stand together, with the words one generation with sex. "
            "In winter eggs lie on a twig, and an arrow leads back to March.")
def aphid_year(c):
    sheet(c, 12.75, 7.0)
    for k, name in enumerate(MONTHS):
        fill = "white" if 1 <= k <= 6 else PALE
        c.polygon([(month(k), BASE), (month(k + 1), BASE), (month(k + 1), TOP), (month(k), TOP)], fill=fill,
                  color="ink", width=0.7)
        words(c, month(k + 0.5), (BASE + TOP) / 2, name)
    egg(c, month(0.4), 1.75)
    c.arrow((month(0.4), 2.0), (month(0.6), 2.7), color="ink", width=0.9)
    aphid(c, month(0.75), 3.4, 0.4)
    sign(c, month(0.75) + 0.5, 3.5)
    words(c, month(0.05), 4.5, "first mother", pos="right", gap=0)
    for y in (2.2, 3.4, 4.6):
        for x in (2.9, 4.75, 6.05):
            aphid(c, month(x), y, 0.36)
            sign(c, month(x) + 0.46, y + 0.1)
        c.arrow((month(1.75), 3.4 + 0.12 * (y - 3.4)), (month(2.42), 3.4 + 0.8 * (y - 3.4)), color="ink", width=0.9)
        c.arrow((month(3.65), y), (month(4.25), y), color="ink", width=0.9)
    words(c, month(4.0), 6.5, "daughters without males,")
    words(c, month(4.0), 6.05, "10 to 30 generations")
    c.segment((month(7.0), 1.5), (month(7.0), 5.6), color="light", width=0.9)
    c.segment((month(9.0), 1.5), (month(9.0), 5.6), color="light", width=0.9)
    aphid(c, month(7.5), 3.4, 0.4)
    sign(c, month(7.5), 2.75)
    aphid(c, month(8.5), 3.4, 0.4, male=True)
    sign(c, month(8.5) - 0.05, 2.6, kind="m")
    words(c, month(8.0), 6.5, "one generation")
    words(c, month(8.0), 6.05, "with sex")
    c.spline([(month(9.3), 3.0), (month(10.1), 3.2), (month(10.9), 3.05), (month(11.8), 3.45)], color="ink",
             width=2.4, closed=False)
    for x, y in ((9.7, 3.32), (10.05, 3.4), (10.4, 3.36), (11.1, 3.32)):
        egg(c, month(x), y)
    words(c, month(10.5), 6.5, "eggs last")
    words(c, month(10.5), 6.05, "the winter")
    c.path([(month(11.5), BASE - 0.1), (month(11.5), 0.3), (month(0.5), 0.3), (month(0.5), BASE - 0.1)], color="accent",
           width=1.2, arrow="->")

"""F11, Chapter 4, fig:blood-and-years. Two stores of blood on one line of years. Sources: the court of appeals of
Arizona (2008), Shoultz (2010), Tarini (2011). The start of the store in Texas is not in our source: an open end."""

from _f11_04 import CODE, box, mid, tint, tube, w, words  # noqa: F401
from bhb.figlib import figure


def at(year):
    return 0.1 + (year - 1988) * 5.05 / 24


def mark(c, year, y):
    c.path([(at(year), y - 0.1), (at(year) + 0.1, y), (at(year), y + 0.1), (at(year) - 0.1, y)], closed=True,
           color="ink", width=1.0, fill="ink")


@figure("f11-04-blood-and-years", size=(w(1), 3.0), aspect="equal",
        alt="A time line from 1988 to 2012 with two lanes. The upper lane is the Havasupai. A bar from 1990 to "
            "1992 reads: blood is given. A thin bar from 1992 to 2003 reads: other questions, nobody is asked. A "
            "mark at 2003 reads: they learn of it. A mark at 2010 reads: blood returned. The lower lane is Texas."
            " A bar with an open left end that stops at 2009 reads: dried blood is kept. A mark at 2009 reads: "
            "families go to court. Behind it stands: over 5 million cards destroyed.")
def years(c):
    y = 0.28
    c.segment((at(1988), y), (at(2012) + 0.12, y), color="ink", width=1.2, arrow="->")
    for n in range(1988, 2013):
        c.segment((at(n), y), (at(n), y + (0.09 if n % 5 == 0 else 0.05)), color="ink", width=0.7)
        if n % 5 == 0:
            mid(c, at(n), y - 0.13, str(n))
    for n in (1990, 1995, 2000, 2005, 2010):
        for lo, hi in ((y + 0.1, 1.2), (2.0, 2.68)) if n == 2010 else ((y + 0.1, 2.68),):   # words stand between
            c.segment((at(n), lo), (at(n), hi), color="light", width=0.6)
    h = 2.1                                                    # the upper lane
    words(c, 0.0, 2.82, "the Havasupai")
    box(c, at(1990), h - 0.13, at(1992), h + 0.13, fill=tint("series1", 0.3))
    words(c, at(1990) - 0.05, h + 0.3, "blood is given")
    box(c, at(1992), h - 0.07, at(2003), h + 0.07, fill=tint("series4", 0.55))
    mid(c, at(1997.6), h - 0.27, ("other questions,", "nobody is asked"))
    mark(c, 2003, h)
    mid(c, at(2003), h + 0.3, "they learn of it")
    mark(c, 2010, h)
    mid(c, at(2009.7), h - 0.31, ("blood", "returned"))
    c.segment((at(2003) + 0.14, h), (at(2010) - 0.14, h), color="muted", width=1.0, dash="dashed")
    g = 1.0                                                    # the lower lane
    words(c, 0.0, g + 0.35, "Texas")
    a, b = at(2000), at(2009)
    c.path([(a, g + 0.1), (b, g + 0.1), (b, g - 0.1), (a, g - 0.1)], color="ink", width=1.0,
           fill=tint("series1", 0.6))
    for d in (-1, 1):
        c.segment((a - 0.55, g + 0.1 * d), (a, g + 0.1 * d), color="ink", width=1.0, dash="dashed")
    mid(c, (a + b) / 2 - 0.1, g + 0.26, "dried blood is kept")
    mark(c, 2009, g)
    mid(c, at(2006), g - 0.29, "families go to court")
    c.segment((b + 0.14, g), (at(2012), g), color="muted", width=1.0, dash="dashed", arrow="->")
    mid(c, at(2009.6), g + 0.34, ("over 5 million", "cards destroyed"))

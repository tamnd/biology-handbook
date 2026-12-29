"""F9, Chapter 6, fig:f9-06-hong-kong-weeks. Hong Kong, May to August 1894, from the papers of the time."""

from datetime import date

from _f9_06 import CODE, w, words  # noqa: F401
from bhb.figlib import figure

DAY0, DAY1 = date(1894, 5, 1), date(1894, 8, 31)
ABOVE = [(date(1894, 5, 10), ["10 May: port", "declared infected"], 1.6, 2.0), (date(1894, 5, 21), ["21 May: group of", "residents refused"], 3.4, 3.7),
         (date(1894, 5, 23), ["23 May: 300 soldiers", "visit houses"], 5.4, 2.0),
         (date(1894, 6, 20), ["20 June: 350 houses", "walled in"], 9.3, 3.5)]
BELOW = [(date(1894, 5, 21), ["21 May: residents ask", "that visits stop"], 2.3, 1.6), (date(1894, 6, 12), ["12 June:", "Kitasato lands"], 3.9, 3.1),
         (date(1894, 6, 14), ["14 June:", "his first find"], 5.45, 4.2), (date(1894, 6, 14), ["14 and 15 June:", "four junks", "to Canton"], 9.0, 1.85),
         (date(1894, 6, 15), ["15 June:", "Yersin lands"], 8.2, 4.2), (date(1894, 7, 30), ["30 July: Yersin's", "paper in Paris"], 12.1, 1.9),
         (date(1894, 8, 25), ["25 August: Kitasato's", "paper in London"], 13.7, 3.6)]


def at(d):
    return 0.5 + 14.9 * (d - DAY0).days / (DAY1 - DAY0).days


@figure("f9-06-hong-kong-weeks", size=(w(1), 3.5), aspect="equal",
        alt="A time line from 1 May to 31 August 1894 with a mark for each week. Above, the government: 10 May, 21 May, 23 May"
            " and 20 June. Below, others: 21 May, 12 June, 14 June, 14 and 15 June, 15 June, 30 July, 25 August.")
def weeks(c):
    c.view(0, 15.87, 0, 10.5)
    y = 5.4
    c.segment((0.5, y), (15.4, y), color="ink", width=1.4)
    for k in range(18):
        x = 0.5 + 14.9 * 7 * k / (DAY1 - DAY0).days
        c.segment((x, y - 0.12), (x, y + 0.12), color="ink", width=0.8)
    for m, name in ((5, "May"), (6, "June"), (7, "July"), (8, "August")):
        x = at(date(1894, m, 1))
        c.segment((x, y - 0.3), (x, y + 0.3), color="ink", width=1.6)
        c.text((x + 0.1, y - 0.45 if m == 5 else y + 0.45), "\\strut " + name, pos="right", size="footnotesize", color="ink")
    for rows, s in ((ABOVE, 1), (BELOW, -1)):
        for d, lines, x, h in rows:
            half = 0.24 * len(lines)
            yy = y + s * h
            c.path([(at(d), y), (x, yy - s * (half + 0.08))], color="muted", width=0.8)
            c.point((at(d), y), color="accent" if s > 0 else "ink", r=2.6)
            words(c, x, yy, lines, 0.46, color="accent" if s > 0 else "ink")
    words(c, 15.4, 10.1, ["the government"], color="accent", pos="left")
    words(c, 0.4, 0.35, ["residents and scientists"], color="ink", pos="right")

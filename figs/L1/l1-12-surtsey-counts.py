"""L1, Chapter 12, fig:l1-12-surtsey-counts. Species of vascular plants on Surtsey, found so far and alive in the year
[@magnusson2014], from data/L1/surtsey-plants."""

from _l1_12 import CODE, frame, rows, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("l1-12-surtsey-counts", size=(w(1), 2.9), aspect="auto",
        alt="A graph of the number of plant species on Surtsey against the year, from 1965 to 2013. The upper row of dots, found so far, climbs from 1 to 21 by 1978, stays level until 1985,"
            " climbs to 68 by 2007 and ends at 69. The lower row of dots, alive in that year, climbs to 13, falls to 11 by 1985, climbs to a peak of 64 in 2007 and falls to 58 in 2013. A"
            " label marks the year 1986, when many gulls began to nest.")
def surtsey_counts(c):
    got = [(int(r["year"]), int(r["ever"]), int(r["present"])) for r in rows("surtsey-plants", "species")]
    c.view(1960, 2016, -11, 82)
    frame(c, (1964, 2014), (0, 75), yname="species of plants", xticks=(1970, 1980, 1990, 2000, 2010), yticks=(0, 20, 40, 60), over=(0.01, 0.02))
    c.segment((1986, 0), (1986, 46), color="muted", width=0.9, dash="dashed")
    c.text((1985.4, 52.5), "\\strut 1986: many gulls", pos="left", color="mutedtext")
    c.text((1985.4, 46.0), "\\strut begin to nest", pos="left", color="mutedtext")
    for x, ever, now in got:
        c.point((x, ever), color="ink", r=1.9, hollow=True)
    for x, _, now in got:
        c.point((x, now), color="plastid", r=1.9)
    c.text((1998.5, 62), "\\strut found so far", pos="left")
    c.text((2001.5, 40), "\\strut alive in that year", pos="right", color="plastid")

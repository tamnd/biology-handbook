"""L1, Chapter 11, fig:l1-11-adak-data (06-otters-urchins-and-kelp.md). Counts of sea otters at two places on Adak, read by
eye from Figure 1C of Estes and others (1998), and the change of urchins and kelps from 1987 to 1997 from their text."""

from _l1_11 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.9
BAY = {1993: 185, 1995: 125, 1996: 70, 1997: 47}
LAGOON = {1993: 113, 1994: 90, 1995: 100, 1996: 101, 1997: 111}


@figure("l1-11-adak-data", size=(W, H), panels=2, aspect="auto",
        alt="Two graphs. Panel a, sea otters counted from 1993 to 1997: in Kuluk Bay they fall from about 185 to 47, in Clam Lagoon they stay between 90 and 113. Panel b, from 1987 to"
            " 1997: the weight of urchins rises from 1 to 8, and the number of kelps falls from 1 to one twelfth.")
def adak_data(a, b):
    a.view(1991.7, 1998.0, -45, 235)
    a.caption = "sea otters counted"
    frame(a, (1992.7, 1997.3), (0, 200), "year", "", xticks=(1993, 1995, 1997), xticklabels=("1993", "1995", "1997"), yticks=(0, 50, 100, 150, 200), over=(0.05, 0.06))
    a.path(list(LAGOON.items()), color="series1", width=1.3)
    a.path(list(BAY.items()), color="series2", width=1.3, dash="dashed")
    for q in LAGOON.items():
        a.point(q, r=2.4, color="series1")
    for u, v in BAY.items():
        p, q = 0.085, 3.6
        a.polygon([(u - p, v - q), (u + p, v - q), (u + p, v + q), (u - p, v + q)], fill="series2", color="series2", width=0.6)
    a.text((1995.05, 160), "\\strut Kuluk Bay", color="series2")
    a.text((1994.05, 68), "\\strut Clam Lagoon", color="series1")
    b.view(-0.35, 4.3, -1.95, 9.55)
    b.caption = "1987 and 1997"
    frame(b, (0, 4.1), (0, 8), "", "value of 1987 set to 1", xticks=(), yticks=(0, 1, 2, 4, 6, 8), over=(0.02, 0.06))
    for x, v, year in ((0.62, 1, "1987"), (1.42, 8, "1997"), (2.68, 1, "1987"), (3.48, 1 / 12, "1997")):
        colour = "series4" if x < 2 else "series3"
        b.polygon([(x - 0.32, 0), (x + 0.32, 0), (x + 0.32, v), (x - 0.32, v)], fill=tint(colour, 0.70), color=colour, width=0.8)
        b.text((x, -0.55), f"\\strut {year}", color="mutedtext")
    b.text((1.02, -1.35), "\\strut weight of urchins", color="series4")
    b.text((3.08, -1.35), "\\strut number of kelps", color="series3")
    b.text((3.48, 0.62), "\\strut 1/12", color="ink")

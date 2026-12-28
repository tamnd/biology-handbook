"""E1, Chapter 16, fig:e1-16-finland (01-drugs-that-stop-working.md). Use of macrolides in Finland and the share of
resistant Streptococcus pyogenes. Data: refs seppala1997 (use) and bassetti1999 (shares by year)."""

from _e1_16 import CODE, bars, plot, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 2
W, H = 2.55, 2.45
SHARE = {1992: 16.5, 1993: 19.0, 1994: 15.6, 1995: 10.0, 1996: 8.6}


@figure("e1-16-finland", size=(w(1), 2.85), panels=PANELS, cols=2,
        alt="Left, a bar chart of the use of macrolides: 2.40 daily doses for 1,000 people a day in 1991 and 1.38 in"
            " 1992. Right, the share of resistant bacteria in percent from 1992 to 1996: 16.5, 19, 15.6, 10 and 8.6.")
def finland(a, b):
    a.view(0, W, 0, H)
    bars(a, (0.42, 0.45, 2.3, 2.0), 3, 1, [(["1991"], 2.40, "2.40", tint("ink", 0.7)), (["1992"], 1.38, "1.38", tint("ink", 0.7))],
         "daily doses for 1,000 people", width=0.5, name_x=0.12)
    a.caption = "use of the drug"
    b.view(0, W, 0, H)
    f = plot(b, (1991.6, 1996.4), (0, 22), (0.42, 0.45, 2.4, 2.0), list(SHARE), (0, 5, 10, 15, 20), "", "resistant (percent)")
    pts = [f(t, v) for t, v in SHARE.items()]
    b.path(pts, color="accent", width=1.4)
    for p in pts:
        b.point(p, r=2.4, color="accent")
    b.text((pts[1][0], pts[1][1] + 0.03), "19", pos="above")
    b.text((pts[4][0], pts[4][1] + 0.03), "8.6", pos="above")
    b.caption = "resistance"

"""P1, Chapter 8, fig:p1-08-five-flasks (section 2). Peas in two flasks and their room, 26 March to 2 April 1909 (peirce1912)."""

from _p1_08 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(0.95), 3.00
ROTTEN = (17.3, 18.7, 24.7, 38.55, 45.1, 50.8, 52.55, 53.3)
CLEAN = (18.4, 18.3, 21.2, 25.9, 31.8, 32.3, 30.7, 30.6)
ROOM = (16.4, 16.25, 16.25, 16.2, 16.2, 16.1, 16.4, 16.5)


@figure("p1-08-five-flasks", size=(W, H), aspect="equal",
        alt="A line graph with days 0 to 7 across and temperature in degrees Celsius from 10 to 60 upward. The rotten flask starts at 17.3, reaches 24.7 on day 2, 45.1 on day "
            "4 and 53.3 on day 7. The clean flask starts at 18.4, reaches 21.2 on day 2, 31.8 on day 4, 32.3 on day 5 and ends at 30.6. The room is a nearly level line at "
            "16 degrees.")
def flasks(c):
    c.view(0, W, 0, H)
    fr = ph.Frame(c, (0, 7), (10, 60), box=(0.46, 0.48, 4.05, H - 0.34))
    fr.axes("", "", xticks=tuple(range(8)), yticks=(10, 20, 30, 40, 50, 60), xticklabels=tuple(str(d) for d in range(8)), yticklabels=("10", "20", "30", "40", "50", "60"), grid=False,
            over=(0.10, 0.06))
    for data, colour, name in ((ROTTEN, "rna", "rotten"), (CLEAN, "plastid", "clean"), (ROOM, "ink", "room")):
        pts = [fr(d, t) for d, t in enumerate(data)]
        c.path(pts, color=colour, width=1.6)
        for q in pts:
            c.point(q, r=2.0, color=colour)
        say(c, pts[-1][0] + 0.20, pts[-1][1], name, pos="right")
    say(c, 0.02, H - 0.10, "temperature in °C", pos="right")
    say(c, (0.46 + 4.05) / 2, 0.13, "days")

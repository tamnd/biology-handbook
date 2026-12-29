"""F9, Chapter 7, fig:f9-07-fly-room. The room to scale (Sturtevant 1965) and the finders (Morgan and Bridges 1916)."""

from _f9_07 import CODE, frame, rect, w, words  # noqa: F401
from bhb.figlib import figure

FOUND = [("Morgan", 12), ("Bridges", 10), ("Stark", 4), ("Rawls", 2), ("Wallace", 2), ("six others", 6)]
DESKS = [(0.4, 13.3), (6.2, 13.3), (12.0, 13.3), (17.8, 13.3), (0.4, 0.4), (6.2, 0.4), (12.0, 0.4), (17.8, 0.4)]


@figure("f9-07-fly-room", size=(w(1), 2.7), panels=2, cols=2, ratios=[1.12, 0.88], aspect="auto",
        alt=("Panel a: a plan of a room, 23 by 16 feet, with eight desks along the two long walls and bottles "
             "on them. A note says that the places are ours. Panel b: bars for the factors found: Morgan 12, "
             "Bridges 10, Stark 4, Rawls 2, Wallace 2, six others 6."))
def room(a, b):
    a.view(-2.6, 25, -6.2, 19)
    rect(a, 0, 0, 23, 16, width=2.0)
    a.segment((23, 6.2), (23, 9.2), color="white", width=3.0)
    a.segment((23, 6.2), (20.4, 7.7), color="ink", width=1.1)
    for k, (x, y) in enumerate(DESKS):
        rect(a, x, y, x + 4.8, y + 2.3, fill="light", width=0.9)
        for j in range(5):
            a.circle((x + 0.6 + 0.9 * j, y + (1.65 if y > 8 else 0.65)), 0.3, color="ink", width=0.7,
                     fill="accent" if k == 0 and j == 0 else "white")
        yc = y - 1.0 if y > 8 else y + 3.3
        a.circle((x + 2.4, yc), 0.62, color="muted", width=0.9, fill="white")
    words(a, 10.0, 8.0, ["eight desks,", "places are ours"], 1.75, color="ink")
    a.path([(0, -1.3), (23, -1.3)], color="ink", width=0.8, arrow="<->")
    a.text((11.5, -2.7), "\\strut 23 feet (7.0 m)", pos="center", size="footnotesize")
    a.path([(-1.2, 0), (-1.2, 16)], color="ink", width=0.8, arrow="<->")
    a.text((-1.4, 17.6), "\\strut 16 feet (4.9 m)", pos="right", size="footnotesize")
    a.caption = "the room"
    n = len(FOUND)
    frame(b, 0, 14, 0.4, n + 0.6, x="factors found", drop=0.24, xticks=[0, 5, 10], yticks=[], grid=False)
    for k, (name, v) in enumerate(FOUND):
        y = n - k
        rect(b, 0, y - 0.3, v, y + 0.3, fill="muted" if k < 2 else "accent", width=0.8)
        b.text((0, y), "\\strut " + name, pos="left", size="footnotesize", gap=5)
        b.text((v, y), str(v), pos="right", size="footnotesize", gap=4)
    b.caption = "the finders"

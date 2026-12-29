"""E4, Chapter 14, fig:e4-14-core (03-the-first-day-of-a-new-era.md). The core of the ring from 506 to 1,335 m below the sea floor, drawn to scale, and its
130 m of melted and broken rock enlarged. Depths of the layers after Gulick and co-workers (2019) and Lowery and co-workers (2018)."""

from _e4_14 import BROKEN, GRANITE, LIME, MELT, SEA, box, line, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
TOP, LOW = 3.1, 0.12
K = (TOP - LOW) / (1335 - 506)


def y_of(depth):
    return TOP - (depth - 506) * K


@figure("e4-14-core", size=(W, H), aspect="equal",
        alt="The drill core as a tall column from 506 to 1,335 metres, to scale: limestone of the time after, 111 metres; melted and broken rock, 130 metres; granite, 588 metres. A second "
            "column enlarges the 130 metres: melt and broken rock, 40 metres, tens of minutes; first rush of the sea, 10 metres, about an hour; rock that settles, 80 metres, hours; sand "
            "of a wave, 0.1 metres, within a day. Above it a thin brown layer, 0.76 metres, years.")
def core(c):
    c.view(0, W, 0, H)
    x0, x1 = 1.12, 1.42
    box(c, x0, y_of(1335), x1, y_of(747), GRANITE)
    box(c, x0, y_of(747), x1, y_of(617), BROKEN)
    box(c, x0, y_of(617), x1, y_of(506), LIME)
    for d, t in ((506, "506 m"), (1335, "1,335 m")):
        say(c, x0 - 0.06, y_of(d) - (0.05 if d == 506 else -0.06), t, pos="left", color="mutedtext")
    say(c, x0 - 0.06, y_of(566), ["limestone,", "111 m"], pos="left")
    say(c, x0 - 0.06, y_of(670), ["broken rock,", "130 m"], pos="left")
    say(c, x0 - 0.06, y_of(1010), ["granite,", "588 m"], pos="left")
    # the enlarged part
    a, b = 2.0, 2.32
    k = 2.42 / 130
    y = 0.3
    parts = [(40, MELT, "melt, broken rock", "40 m", "tens of minutes"), (10, SEA, "first rush of the sea", "10 m", "about an hour"),
             (80, BROKEN, "rock that settles", "80 m", "hours"), (0.1, tint("accent", 0.35), "sand of a wave", "0.1 m", "within a day"),
             (0.76, tint("rna", 0.3), "brown mud", "0.76 m", "years")]
    line(c, (x1, y_of(747)), (a, y), color="muted", width=0.8)
    rows = []
    for m, fill, name, thick, time in parts:
        high = max(m * k, 0.1)
        box(c, a, y, b, y + high, fill)
        rows.append((y + high / 2, name, thick, time))
        y += high
        if m == 0.1:
            line(c, (x1, y_of(617)), (a, y), color="muted", width=0.8)
    rows[3] = (rows[3][0] - 0.04, *rows[3][1:])
    rows[4] = (rows[4][0] + 0.06, *rows[4][1:])
    for yy, name, thick, time in rows:
        say(c, b + 0.08, yy, name, pos="right")
        say(c, 4.2, yy, thick, pos="left")
        say(c, 4.3, yy, time, pos="right", color="accent")
    say(c, 4.2, TOP + 0.3, "thickness", pos="left", color="mutedtext")
    say(c, 4.3, TOP + 0.3, "time", pos="right", color="mutedtext")

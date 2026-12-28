"""F12, Chapter 11, fig:f12-11-bunker (section 3). Nine nights with daylight and nine in the bunker, by the rule "one hour later each day"."""

from _f12_11 import FAINT, GREY, RED, head, say, w
from bhb.figlib import figure

W, H = w(1), 2.85
ROW, TOP, BAR = 0.20, 2.32, 0.125
SPAN = 2.18
FIRST, LAST = 18, 42        # from 18:00 to 18:00 the next day


def chart(c, x0, name, late, fill):
    k = SPAN / (LAST - FIRST)
    x = lambda h: x0 + k * (h - FIRST)
    head(c, x0 + SPAN / 2, H - 0.13, name)
    low = TOP - 9 * ROW + ROW / 2
    for i in range(9):
        y = TOP - i * ROW
        if i % 2 == 0:
            c.polygon([(x0, y - ROW / 2), (x0 + SPAN, y - ROW / 2), (x0 + SPAN, y + ROW / 2), (x0, y + ROW / 2)], fill=FAINT, color=None)
        a = 23 + late * i
        c.polygon([(x(a), y - BAR / 2), (x(a + 8), y - BAR / 2), (x(a + 8), y + BAR / 2), (x(a), y + BAR / 2)], fill=fill, color="ink", width=0.7)
        say(c, x0 - 0.10, y, str(i + 1))
    c.segment((x0, low), (x0 + SPAN, low), color="ink", width=0.9)
    for h in (18, 23, 31, 39):
        c.segment((x(h), low), (x(h), low - 0.05), color="ink", width=0.9)
        say(c, x(h), low - 0.17, f"{h % 24}:00")


@figure("f12-11-bunker", size=(W, H), aspect="equal",
        alt="Two charts side by side, each with nine rows for nine days. A bar shows the sleep. Left, with daylight: the bars stand under each other, from 11 at night "
            "to 7. Right, without daylight: each bar begins one hour later than the bar above, so that the bars make a staircase. The last one ends at 3 in the afternoon.")
def bunker(c):
    c.view(0, W, 0, H)
    chart(c, 0.42, "with daylight", 0, GREY)
    chart(c, W - SPAN - 0.12, "in the bunker", 1, RED)
    say(c, W / 2, 0.10, "hour of the day; the rows are days 1 to 9")

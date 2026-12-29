"""F6, Chapter 9, fig:f6-09-along-the-read (05-doubt-along-the-read.md). The mean chance of a wrong letter at each of the 154
places of the 1,000 reads: of all, of the reads that run into the adapter, and of the rest."""

from _f6_09 import ADAPTER, chance, reads, say, w
from bhb.figlib import figure

W, H = w(1), 3.30
X0, X1, Y0, Y1 = -17.0, 160.0, -5.2, 29.5


def curve(group):
    return [(i + 1, 1000 * sum(chance(s[i]) for _, s in group) / len(group)) for i in range(154)]


@figure("f6-09-along-the-read", size=(W, H), aspect="auto",
        alt="A graph with the letter of the read from 1 to 154 along the bottom and the expected wrong letters in 1,000 up the side, from 0 to 25. Three jagged lines start a little above zero, fall near the tenth letter and stay near 1 until about letter 40. The red line, 595 reads with an adapter, "
            "climbs first and ends near 22. The black line, all 1,000 reads, climbs to about 16. The blue line, 405 reads without an adapter, stays below 5 until the last letter, where it jumps to 8.")
def along(c):
    c.view(X0, X1, Y0, Y1)
    data = reads()
    ran = [r for r in data if ADAPTER in r[0]]
    rest = [r for r in data if ADAPTER not in r[0]]
    assert (len(data), len(ran), len(rest)) == (1000, 595, 405)
    c.axes(0, 156, 0, 27, xlabel="", ylabel="", xticks=[1, 25, 50, 75, 100, 125, 154], yticks=[5, 10, 15, 20, 25], origin=(0, 0), over=2.0)
    c.path(curve(rest), color="water", width=1.4)
    c.path(curve(data), color="ink", width=1.4)
    c.path(curve(ran), color="accent", width=1.6)
    say(c, 77, -3.9, "letter of the read, counted from 1")
    say(c, 3, 28.3, "wrong letters in 1,000", pos="right")
    say(c, 74, 17.6, "595 reads that run", pos="center", color="accent")
    say(c, 74, 15.6, "into the adapter", pos="center", color="accent")
    c.path([(103, 15.6), (134, 13.0)], color="muted", width=0.6)
    say(c, 60, 9.6, "all 1,000 reads", pos="center")
    c.path([(82, 9.6), (125, 6.2)], color="muted", width=0.6)
    say(c, 40, 6.0, "405 reads without it", pos="center", color="water")
    c.path([(68, 6.0), (113, 1.9)], color="muted", width=0.6)

"""E4, Chapter 16, fig:e4-16-five-losses (04-five-losses-and-the-quiet-ones.md). The share of sea genera lost in each of 87 stages."""

from statistics import median

from _e4_16 import GREY, box, line, say, table, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.95
BIG = ("Katian", "Hirnantian", "Frasnian", "Famennian", "Changhsingian", "Rhaetian", "Maastrichtian")


def shares():
    """(start, end, percent lost, name) of the stages since 486.85, without the last one of the Pleistocene."""
    out = []
    for r in table("stages"):
        if float(r["start_ma"]) <= 486.85 and r["stage"] != "Late Pleistocene":
            out.append((float(r["start_ma"]), float(r["end_ma"]), 100 * int(r["last_here"]) / (int(r["last_here"]) + int(r["range_through"])), r["stage"]))
    assert len(out) == 87 and round(median(s[2] for s in out), 1) == 10.7
    assert [round(s[2]) for s in out if s[3] in BIG] == [45, 18, 25, 28, 49, 28, 31]
    return out


@figure("e4-16-five-losses", size=(W, H), aspect="equal",
        alt="Bars over a time axis from 487 million years ago to today, one for each of 87 stages, as wide as the stage. The height is the share of genera that entered the stage and were not found "
            "again. Coloured bars mark the five losses: Ordovician 45 and 18 percent, Devonian 25 and 28, Permian 49, Triassic 28, Cretaceous 31. Most grey bars stay below 20 percent, but a few old "
            "ones reach 46, 35 and 34. A dashed line at 10.7 percent marks the middle value.")
def five_losses(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (-490, 0), (0, 50), box=(0.42, 0.50, 5.08, 2.45))
    for a, b, high, name in shares():
        p, q = f(-a, 0), f(-b, high)
        box(c, p[0], p[1], q[0], q[1], "accent" if name in BIG else GREY, color="white", width=0.25)
    line(c, tuple(f(-490, 50)), tuple(f(-490, 0)), tuple(f(0, 0)), width=0.9)
    for t in range(0, 51, 10):
        p = f(-490, t)
        line(c, (p[0] - 0.04, p[1]), tuple(p), width=0.7)
        c.label(tuple(p), str(t), pos="left", tick=True)
    for t in range(0, 401, 100):
        p = f(-t, 0)
        line(c, tuple(p), (p[0], p[1] - 0.04), width=0.7)
        c.label((p[0], p[1] - 0.02), str(t), pos="below", tick=True)
    line(c, tuple(f(-490, 10.7)), tuple(f(0, 10.7)), width=1.0, dash="dashed")
    say(c, 0.10, 2.80, "genera lost in the stage, in percent", pos="right")
    say(c, 2.75, 0.13, "million years ago")
    for t, high, word in ((449, 45.4, "Ordovician"), (253, 49.4, "Permian"), (203.5, 28.3, "Triassic"), (69, 31.0, "Cretaceous")):
        say(c, *f(-t, high + 3.0), word, color="accent")
    say(c, *f(-381, 30.7), "Devonian", pos="right", color="accent")      # right of a tall quiet stage

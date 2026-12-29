"""E4, Chapter 16, fig:e4-16-coelacanths (05-the-fish-that-had-not-died-out.md). Three coelacanths at one length, two of them restored."""

from _e4_16 import foreyia, latimeria, line, miguashaia, say, w
from bhb.figlib import figure

W, H = w(1), 3.6
LONG = 2.42


@figure("e4-16-coelacanths", size=(W, H), aspect="equal",
        alt="Three fishes in outline, each drawn at the same length. Top: Miguashaia from the Devonian, slender, with a tail whose upper lobe is longer and bends up. Middle: Foreyia from the Triassic, "
            "short and high, with a head like a dome, a small mouth that points down and a large tail fin. Bottom: Latimeria of today, stout, with fins on stalks and a tail in three parts, and a "
            "scale bar of 20 centimetres.")
def coelacanths(c):
    c.view(0, W, 0, H)
    for y, draw, words in ((3.17, miguashaia, ["$Miguashaia$, Devonian", "slender, the body", "bends up into the tail"]), (1.89, foreyia, ["$Foreyia$, Triassic", "head like a dome, small", "mouth that points down"]),
                           (0.74, latimeria, ["$Latimeria$, today", "fins on stalks,", "a tail in three parts"])):
        draw(c, 0.22, y, LONG)
        say(c, 2.92, y + 0.165, words, pos="right")
    bar = LONG * 20 / 116
    for x in (0.22, 0.22 + bar):
        line(c, (x, 0.09), (x, 0.17))
    line(c, (0.22, 0.13), (0.22 + bar, 0.13), width=1.4)
    say(c, 0.22 + bar + 0.05, 0.13, "20 cm, for $Latimeria$ only", pos="right")

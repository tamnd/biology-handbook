"""E4, Chapter 6, fig:e4-06-summary (summary.md). The chapter on one page: the signs of ice, the snowball, life through it, the large bodies."""

from _e4_06 import CLEAR, CODE, SAND, dickinsonia, frond, globe, kimberella, rake, say, stones, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.6


@figure("e4-06-summary", size=(W, H), aspect="equal",
        alt="Four fields. Signs of ice: a block of rock with angular stones under a pale layer; stones, tilt, pale layer. A white planet: a white globe beside a globe with small caps; ice"
            " throws light back, volcanic gas ends it. Three bodies: Dickinsonia with the word fat, Kimberella with the words gut and scratches, a frond of Charnia with the word growth."
            " Dates: 717 to 635 the two long ice ages, about 575 the first large fossils so far, 558 the fat, 538.8 the end.")
def summary(c):
    c.view(0, W, 0, H)
    m, h = 2.5, 1.95
    c.segment((m, h), (m, H - 0.06), color="muted", width=0.8)
    c.segment((0.04, h), (W - 0.04, h), color="muted", width=0.8)
    say(c, 0.05, H - 0.14, "\\textbf{Signs of ice}", pos="right")
    say(c, m + 0.13, H - 0.14, "\\textbf{A white planet}", pos="right")
    say(c, 0.05, h - 0.17, "\\textbf{Three bodies and what speaks for an animal}", pos="right")
    c.polygon([(0.12, 2.1), (1.2, 2.1), (1.2, 2.85), (0.12, 2.85)], fill=tint("series2", 0.72), color="ink", width=0.8)
    c.polygon([(0.12, 2.85), (1.2, 2.85), (1.2, 3.05), (0.12, 3.05)], fill="white", color="ink", width=0.8)
    stones(c, (0.14, 2.12, 1.18, 2.83), [0.13, 0.1, 0.09, 0.08, 0.07, 0.06, 0.05, 0.045, 0.04, 0.035, 0.03, 0.03], "e4-06-sum", fill=tint("muted", 0.4))
    say(c, 1.3, 2.95, "pale layer", pos="right")
    say(c, 1.3, 2.55, ["stones,", "tilt of magnets"], pos="right")
    globe(c, 3.1, 2.68, 0.38, ice=0)
    globe(c, 4.6, 2.68, 0.38, ice=70)
    c.arrow((3.62, 2.68), (4.08, 2.68), color="ink", width=2.0)
    say(c, 3.1, 2.16, "light goes back")
    say(c, 4.52, 2.16, "gas ends it")
    dickinsonia(c, 0.72, 0.98, 0.92, n=24, width=0.8, fine=0.35)
    say(c, 0.72, 0.3, ["\\emph{Dickinsonia}", "fat"])
    kimberella(c, 2.38, 1.0, 1.05, turn=-90, neck=True)
    rake(c, 2.8, 1.0, 0.42, turn=-90, n=5, spread=64, gap=0.45)
    say(c, 2.6, 0.3, ["\\emph{Kimberella}", "gut and scratches"])
    frond(c, 4.45, 0.45, 1.12, n=14, wide=0.38, width=0.6, fine=0.25, ribs=5, turn=0)
    say(c, 4.45, 0.3, ["\\emph{Charnia}", "growth"])

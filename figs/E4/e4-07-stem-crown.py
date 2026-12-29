"""E4, Chapter 7, fig:e4-07-stem-crown (06-stem-and-crown.md). Stem and crown of the arthropods, in outline after Budd
1996, Daley and others 2018 and Smith and Caron 2015. The points where branches part are not dated."""

from _e4_07 import (CODE, LIVE, anomalocaris, beetle, cross, hallucigenia, head, lead, opabinia, paint, say, spider,  # noqa: F401
                    trilobite, velvet_worm, w)
from bhb.figlib import figure, tint

W, H = w(1), 3.56
NOW = 4.22


@figure("e4-07-stem-crown", size=(W, H), aspect="equal",
        alt="A tree from left to right. Living velvet worms and living arthropods end at the right. Hallucigenia leaves the branch of the velvet worms. On the branch to the arthropods Opabinia leaves after a mark for eyes, and Anomalocaris after a mark for a jointed claw. After a mark for a hard body comes the last common ancestor, and a shaded crown with spiders, trilobites and insects.")
def stem_crown(c):
    c.view(0, W, 0, H)
    base, top = 1.42, 3.18      # the line of the arthropods; the line of the velvet worms
    c.polygon([(2.86, base), (NOW, 1.98), (W - 0.02, 1.98), (W - 0.02, 0.36), (NOW, 0.36)], fill=tint("plastid", 0.80), color=None)

    def limb(*p, width=1.6):
        c.path(list(p), color="ink", width=width)

    limb((0.12, 2.10), (0.42, 2.10))
    limb((0.42, 2.10), (0.42, top), (NOW, top))
    limb((0.42, 2.10), (0.42, base), (2.86, base))
    limb((1.10, top), (1.10, 2.76), (1.55, 2.76))
    limb((1.20, base), (1.20, 2.32), (1.62, 2.32))
    limb((2.02, base), (2.02, 2.00), (2.36, 2.00))
    limb((2.86, base), (2.86, 1.78), (NOW, 1.78))
    limb((2.86, base), (2.86, 0.92), (3.12, 0.92))
    limb((3.12, 0.92), (3.12, 1.20), (3.70, 1.20))
    limb((3.12, 0.92), (3.12, 0.72), (NOW, 0.72))
    for x, y in ((1.60, 2.76), (1.67, 2.32), (2.41, 2.00), (3.75, 1.20)):
        cross(c, x, y)
    c.circle((2.86, base), 0.055, fill="ink", color="ink", width=0.6)
    for x, y0, words, wx, wy in ((0.80, base, "eyes", 0.80, 1.18), (1.62, base, "jointed claw", 1.62, 1.18), (2.46, base, ["hard body,", "jointed legs"], 2.36, 1.18)):
        c.segment((x, y0 - 0.10), (x, y0 + 0.10), color="ink", width=2.6)
        say(c, wx, wy, words)
    paint(c, velvet_worm(), 4.34, top - 0.12, 0.62, width=0.7)
    say(c, 4.62, top - 0.30, "velvet worms")
    paint(c, hallucigenia(2015), 1.76, 2.54, 0.62, width=0.5)
    say(c, 2.56, 2.76, "\\textit{Hallucigenia}", pos="right")
    paint(c, opabinia(), 1.80, 2.32, 0.56, width=0.5)
    say(c, 2.56, 2.34, "\\textit{Opabinia}", pos="right")
    paint(c, anomalocaris(), 2.56, 1.98, 0.50, width=0.5)
    say(c, 3.24, 2.10, "\\textit{Anomalocaris}", pos="right")
    paint(c, spider(), 4.36, 1.78, 0.44, width=0.6)
    say(c, 4.62, 1.46, "spiders")
    paint(c, trilobite(), 3.86, 1.20, 0.40, width=0.6)
    say(c, 4.32, 1.16, "trilobites", pos="right")
    paint(c, beetle(), 4.36, 0.76, 0.38, width=0.6)
    say(c, 5.22, 0.48, "insects, shrimps", pos="left")
    head(c, 3.46, 0.36, "crown")
    c.path([(0.42, 0.62), (0.42, 0.54), (2.84, 0.54), (2.84, 0.62)], color="ink", width=1.0)
    head(c, 1.63, 0.36, "stem")
    head(c, NOW + 0.42, H - 0.10, "living now")
    cross(c, 0.52, 0.10)
    say(c, 0.62, 0.09, "died out", pos="right")
    c.circle((1.62, 0.10), 0.055, fill="ink", color="ink", width=0.6)
    say(c, 1.74, 0.09, "last common ancestor of the living arthropods", pos="right")

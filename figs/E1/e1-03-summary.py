"""E1, Chapter 3, fig:e1-03-summary. Seven animals and the features that they share: the bars lie one inside another."""

from _e1_03 import w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
NAMES = ["trout", "frog", "sparrow", "mouse", "macaque", "chimpanzee", "human"]
BARS = [("backbone", 0, 0), ("four limbs", 1, 1), ("hair and milk", 3, 2), ("GULO broken in the same place", 4, 3),
        ("two chromosomes joined into one", 6, 4)]


@figure("e1-03-summary", size=(W, H), aspect="equal",
        alt="Seven animals in a row: trout, frog, sparrow, mouse, macaque, chimpanzee and human. Five bars lie above them and "
            "all end at the human. Backbone covers all seven. Four limbs covers six, from the frog. Hair and milk covers "
            "four, from the mouse. GULO broken in the same place covers macaque, chimpanzee and human. Two chromosomes "
            "joined into one covers the human only. Each bar lies within the one below it.")
def summary(c):
    c.view(0, W, 0, H)
    s = W / 7
    for i, n in enumerate(NAMES):
        c.text((s * (i + 0.5), 0.12), n, pos="center")
        c.segment((s * (i + 0.5), 0.26), (s * (i + 0.5), 0.40), color="muted", width=0.8)
    for name, first, k in BARS:
        y = 0.60 + 0.46 * k
        c.rounded_rect(s * first + 0.04, y - 0.16, W - 0.04, y + 0.16, 0.06, color="accent", width=1.0,
                       fill=tint("accent", 0.85 - 0.12 * k))
        if first >= 3:
            c.text((s * first - 0.02, y), name, pos="left")
        else:
            c.text((s * (first + 7) / 2, y), name, pos="center")

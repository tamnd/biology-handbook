"""E4, Chapter 12, fig:e4-12-return (07-the-slow-return.md). What was missing and what was found in the 15 million years after the loss.
Limits of the ages from ics2026; coal gap from retallack1996, coral gap from stanley2003, oxygen from lau2016; finds from dai2023b,
brayard2017, kear2023 and hu2011. The dates are on the axis with a minus sign, so that the past lies at the left."""

from _e4_12 import fish, sea_reptile, shrimp, sponges
from bhb.figlib import figure, tint

GAPS = [("no coal known", 251.9, 247.0, 247.0, "ink"), ("no coral reefs known", 251.9, 246.0, 244.2, "signal"), ("low oxygen in much of the sea", 251.9, 248.0, 246.0, "water")]


@figure("e4-12-return", size=(5.29, 3.5), aspect="equal",
        alt="A time line from 252 to 236 million years ago with the Early, Middle and Late Triassic above. Three bars show gaps: no coal to 247, no coral reefs to "
            "about 245 and low oxygen to about 247, the last two with a fading end. Below, dots mark finds at Guiyang, in Idaho, on Spitsbergen and at Luoping, "
            "with drawings of a fish, a sponge, a sea reptile and a shrimp.")
def back(c):
    K = 5.29 / 17.4                                # inches for one million years
    c.view(-252.75, -252.75 + 17.4, 0, 3.5 / K)
    top = 3.5 / K
    y0, y1 = top - 0.95, top - 0.1
    for a, b, words, k in ((251.9, 247.0, "Early Triassic", 0.72), (247.0, 237.0, "Middle Triassic", 0.82), (237.0, 235.6, "Late", 0.72)):
        c.polygon([(-a, y0), (-b, y0), (-b, y1), (-a, y1)], fill=tint("plastid", k), color="plastid", width=0.7)
        c.text((-(a + b) / 2, (y0 + y1) / 2), "\\strut " + words)
    for k, (words, a, b, d, color) in enumerate(GAPS):
        y = y0 - 0.95 - 1.0 * k
        c.polygon([(-a, y - 0.3), (-b, y - 0.3), (-b, y + 0.3), (-a, y + 0.3)], fill=tint(color, 0.55), color=None, width=0)
        n = 8
        for j in range(n if d < b else 0):
            u, v = b + (d - b) * j / n, b + (d - b) * (j + 1) / n
            c.polygon([(-u, y - 0.3), (-v, y - 0.3), (-v, y + 0.3), (-u, y + 0.3)], fill=tint(color, 0.55 + 0.42 * (j + 0.5) / n), color=None, width=0)
        c.text((-d + 0.25, y), "\\strut " + words, pos="right")
    line = 2.0
    c.path([(-252.4, line), (-235.6, line)], color="ink", width=0.9)
    for t in range(252, 235, -2):
        c.path([(-t, line - 0.13), (-t, line + 0.13)], color="ink", width=0.8)
        c.text((-t, line - 0.55), str(t), size="footnotesize")
    c.text((-244, line - 1.4), "\\strut million years ago")
    for age, tip in ((250.83, (-251.25, 4.75)), (250.6, (-249.15, 4.45)), (250.0, (-248.35, 3.15)), (244.0, (-243.0, 3.25))):
        c.path([(-age, line), tip], color="muted", width=0.6)
        c.point((-age, line), color="accent", r=2.6)
    fish(c, -251.2, 6.05, 1.9)
    sponges(c, -248.8, 5.45, 1.5)
    sea_reptile(c, -246.7, 4.15, 3.4)
    shrimp(c, -242.6, 4.6, 2.0)
    for x, y, words in ((-251.3, 5.15, "Guiyang"), (-248.8, 4.9, "Idaho"), (-246.9, 3.05, "Spitsbergen"), (-242.7, 3.55, "Luoping")):
        c.text((x, y), "\\strut " + words)

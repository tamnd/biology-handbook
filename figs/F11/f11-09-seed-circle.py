"""F11, Chapter 9, fig:f11-09-seed-circle. Where a right can cut the round of the seed
[@bowman2013; @nhandan2026b; @shelton2018]."""

import math

from _f11_09 import CODE, SOIL, box, hx, inch, mid, oval, plant, sack, w, words  # noqa: F401
from bhb.figlib import figure, tint

LAWS = [("United States, 2013", "patented soybeans", "no"), ("Viet Nam", "protected variety, own land", "yes"),
        ("Bangladesh", "public aubergine", "yes")]


@figure("f11-09-seed-circle", size=(w(0.95), 2.6), aspect="equal",
        alt="A ring of four stops joined by arrows: sow, grow, harvest, keep seed. The arrow from keep seed back to sow is cut "
            "by a short double bar, marked: a right can cut here. Three lines on the right say who may sow kept seed. United "
            "States, 2013: patented soybeans, no. Viet Nam: protected variety, own land, yes. Bangladesh: public aubergine, "
            "yes.")
def seed_circle(c):
    inch(c)
    x, y, r = 1.28, 1.2, 0.86
    for a, b in ((68, 14), (-14, -62), (-118, -166), (166, 112)):
        pts = oval(x, y, r, r, a, b, 24)
        c.path(pts[:-1], color="ink", width=1.3)
        c.arrow(pts[-3], pts[-1], color="ink", width=1.3)
    mid(c, x, y + r, "sow")
    mid(c, x + r, y, "grow")
    mid(c, x, y - r, "harvest")
    mid(c, x - r, y, "keep seed")
    a = math.radians(141)                                      # the cut
    for d in (-0.035, 0.035):
        t = a + d / r
        c.segment((x + (r - 0.13) * math.cos(t), y + (r - 0.13) * math.sin(t)),
                  (x + (r + 0.13) * math.cos(t), y + (r + 0.13) * math.sin(t)), color="ink", width=2.0)
    words(c, 0.0, 2.33, ("a right can", "cut here"))
    box(c, x - 0.2, y + 0.42, x + 0.2, y + 0.52, fill=SOIL, width=0.8)          # sow: seed in the soil
    for dx in (-0.12, 0.0, 0.12):
        c.path(oval(x + dx, y + 0.59, 0.03, 0.045), closed=True, color="ink", width=0.7, fill="white")
    plant(c, x + 0.4, y - 0.2, 0.72)
    for k in range(3):                                         # harvest: a heap of pods
        c.path(oval(x - 0.15 + 0.15 * k, y - 0.6, 0.09, 0.045), closed=True, color="ink", width=0.8,
               fill=tint("series3", 0.55))
    for k in range(2):
        c.path(oval(x - 0.075 + 0.15 * k, y - 0.53, 0.09, 0.045), closed=True, color="ink", width=0.8,
               fill=tint("series3", 0.55))
    sack(c, x - 0.28, y - 0.17, 0.85)
    words(c, 2.62, 2.33, "who may sow kept seed?")
    for k, (land, what, answer) in enumerate(LAWS):
        h = 1.72 - 0.68 * k
        words(c, 2.62, h + 0.085, (land, what), step=0.18)
        c.rounded_rect(4.5, h - 0.14, 5.0, h + 0.14, 0.06, color="ink", width=1.0, fill="white")
        mid(c, 4.75, h, answer)
        if k < 2:
            c.segment((2.62, h - 0.34), (5.0, h - 0.34), color="muted", width=0.6)

"""C1, Chapter 9, fig:chapter-map (index.md). The path of the chapter: the common currency leads to the two stations,
the mitochondrion and the chloroplast, which both arrive at their bacterial past, and from there to the wider scales.
The lab hangs below. A map, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import ATP, GREEN, INNER, dna_ring

CODE = "C1"


def box(c, cx, cy, w, h, num, title, color="ink"):
    c.rounded_rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 0.12,
                   color=color, width=1.4, fill=tint(color, 0.93))
    c.text((cx - w / 2 + 0.12, cy + h / 2 - 0.14), num, pos="center", color="muted")
    c.text((cx, cy - 0.16), title, pos="center")


@figure("c1-09-chapter-map", size=(4.8, 2.9),
        alt="A path with six stops. The common currency leads to two parallel stops, the mitochondrion and the "
            "chloroplast. Both arrive at once free bacteria, which holds a ring of DNA. From there the path goes to "
            "across scales. The lab hangs below the once free bacteria stop. Section numbers 1 to 6 and 5 for the "
            "lab.")
def chapter_map(c):
    w, h = 1.5, 0.68
    x0, x1, x2, x3 = 0.0, 1.75, 3.5, 5.25
    yc = 1.6
    yt, yb = yc + 0.92, yc - 0.92
    box(c, x0, yc, w, h, "1", "common currency")
    c.circle((x0, yc + 0.17), 0.09, fill=tint(ATP, 0.3), color=ATP, width=1.0)
    box(c, x1, yt, w, h, "2", "mitochondrion")
    c.rounded_rect(x1 - 0.16, yt + 0.12, x1 + 0.16, yt + 0.24, 0.05, color=INNER, width=0.9, fill=tint(INNER, 0.6))
    box(c, x1, yb, w, h, "3", "chloroplast")
    for dy in (-0.03, 0.0, 0.03):
        c.segment((x1 - 0.1, yb + 0.18 + dy), (x1 + 0.1, yb + 0.18 + dy), color=GREEN, width=1.2)
    box(c, x2, yc, w, h, "4", "free bacteria")
    dna_ring(c, (x2, yc + 0.17), 0.09)
    box(c, x3, yc, w, h, "6", "across scales")
    ylab = yb - 1.05
    box(c, x2, ylab, w, h, "5", "yeast lab", "muted")
    c.arc((x2, ylab + 0.17), 0.12, 20, 160, color="muted", width=1.0)
    c.arrow((x0 + w / 2, yc), (x1 - w / 2, yt), width=1.3)
    c.arrow((x0 + w / 2, yc), (x1 - w / 2, yb), width=1.3)
    c.arrow((x1 + w / 2, yt), (x2 - w / 2, yc), width=1.3)
    c.arrow((x1 + w / 2, yb), (x2 - w / 2, yc), width=1.3)
    c.arrow((x2 + w / 2, yc), (x3 - w / 2, yc), width=1.3)
    c.arrow((x2, yc - h / 2), (x2, ylab + h / 2), width=1.1, color="muted")

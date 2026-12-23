"""F2, Chapter 14, fig:chapter-map. The six stops of the chapter."""

from _f2_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.1, "What an\nacid does"),
    (3.3, "Conjugate\npairs"),
    (5.5, "Water splits\nitself"),
    (7.0, "The pH\nscale"),
    (8.9, "Strong and\nweak"),
    (10.8, "Acids and bases\nof life"),
]


@figure("f2-14-chapter-map", size=(w(0.9), 2.4), aspect="auto",
        alt="A path with six stops, left to right. What an acid does, a molecule handing a small hydrogen ion to"
            " another molecule. Conjugate pairs, two linked boxes, one with a hydrogen ion and one without. Water"
            " splits itself, two water molecules trading a hydrogen ion. The pH scale, a short ruler marked 0 to 14."
            " Strong and weak, two beakers, one fully split into ions and one mostly whole. The acids and bases of"
            " life, a stomach and a drop of blood. The last stop is drawn a little larger.")
def chapter_map(c):
    y = 1.2
    c.path([(0.5, y), (11.4, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 5 else 0.54
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.3), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.04, y), (STOPS[i + 1][0] - r - 0.08, y), color="muted", width=0.8)
    # stop 1: a molecule handing a proton
    c.point((0.95, y + 0.05), color="ink", r=1.6)
    c.arrow((1.02, y + 0.14), (1.26, y + 0.14), color="accent", width=0.7)
    c.point((1.3, y + 0.05), color="ink", r=1.6)
    # stop 2: two linked boxes, one with H+
    c.rounded_rect(3.06, y - 0.14, 3.26, y + 0.14, 0.03, color="ink", width=0.7)
    c.rounded_rect(3.34, y - 0.14, 3.54, y + 0.14, 0.03, color="muted", width=0.7)
    c.text((3.44, y), "+", pos="center", size="scriptsize", color="accent")
    # stop 3: two waters trading a proton
    c.point((5.32, y), color="ink", r=1.8)
    c.point((5.68, y), color="ink", r=1.8)
    c.arrow((5.4, y + 0.14), (5.6, y + 0.14), color="accent", width=0.7)
    # stop 4: a short ruler
    c.path([(6.74, y - 0.02), (7.26, y - 0.02)], color="ink", width=0.8)
    for tx in (6.78, 6.92, 7.06, 7.2):
        c.path([(tx, y - 0.02), (tx, y + 0.08)], color="muted", width=0.5)
    # stop 5: two beakers
    c.rounded_rect(8.6, y - 0.14, 8.78, y + 0.1, 0.02, color="accent", width=0.6)
    c.rounded_rect(8.98, y - 0.14, 9.16, y + 0.1, 0.02, color="muted", width=0.6)
    # stop 6: a stomach and a drop of blood
    c.arc((10.72, y + 0.02), 0.16, 20, 320, color="ink", width=0.8)
    c.point((10.98, y - 0.06), color="accent", r=2.0)

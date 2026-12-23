"""F2, Chapter 15, fig:chapter-map. The five stops of the chapter."""

from _f2_15 import CODE, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    (1.1, "What a\nbuffer is"),
    (3.3, "How the pair\nholds the line"),
    (5.5, "The\nequation"),
    (7.7, "Capacity and\nthe useful range"),
    (9.9, "The buffers\nof the body"),
]


@figure("f2-15-chapter-map", size=(w(0.9), 2.3), aspect="auto",
        alt="A path with five stops, left to right. What a buffer is, a glass with a weak acid and its conjugate base"
            " drawn as two kinds of particle. How the pair holds the line, an arrow of added acid met by one partner."
            " The Henderson-Hasselbalch equation, the line pH equals pKa plus log of a ratio. Buffer capacity and the"
            " useful range, a curve with a flat top and a marked band. The buffers of the body, a red blood cell"
            " between a lung and a muscle. The last stop is drawn a little larger.")
def chapter_map(c):
    y = 1.15
    c.path([(0.5, y), (10.5, y)], color="light", width=1.2)
    for i, (x, label) in enumerate(STOPS):
        r = 0.42 if i < 4 else 0.52
        c.circle((x, y), r, color="ink", width=0.9, fill="white")
        c.text((x, y - r - 0.3), label.replace("\n", " "), pos="center", size="footnotesize", color="ink")
        if i < len(STOPS) - 1:
            c.arrow((x + r + 0.05, y), (STOPS[i + 1][0] - 0.55, y), color="muted", width=0.8)
    # stop 1: two kinds of particle in a glass
    c.point((0.98, y + 0.08), color="accent", r=1.6)
    c.point((1.22, y - 0.06), color="muted", r=1.6)
    # stop 2: an added acid met by a partner
    c.arrow((3.02, y + 0.12), (3.3, y + 0.12), color="accent", width=0.7)
    c.point((3.4, y - 0.08), color="muted", r=1.6)
    # stop 3: the ratio line
    c.text((3.3, y - 0.02), "pH", pos="center", size="scriptsize", color="accent")
    # stop 4: a flat-topped hump
    c.path([(7.42, y - 0.12), (7.6, y + 0.12), (7.8, y + 0.12), (7.98, y - 0.12)], color="accent", width=0.8,
           smooth=True)
    # stop 5: a red cell between lung and muscle
    c.circle((9.9, y + 0.02), 0.16, color="accent", width=0.8)
    c.circle((9.6, y + 0.04), 0.1, color="muted", width=0.6)
    c.polygon([(10.12, y - 0.08), (10.3, y - 0.08), (10.21, y + 0.12)], color="muted", width=0.6)

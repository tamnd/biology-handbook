"""F9, Chapter 8, fig:f9-08-chapter-map. The six stops of the chapter. Not to scale."""

from _f9_08 import CODE, bandage, film, helix, letters, thread, tube, w, words  # noqa: F401
from bhb.figlib import figure


def mice(c, x, y):
    c.spline([(x - 1.0, y - 0.3), (x - 0.85, y + 0.12), (x - 0.4, y + 0.22), (x - 0.05, y + 0.02), (x + 0.2, y - 0.22),
              (x - 0.05, y - 0.34), (x - 0.6, y - 0.36)], color="ink", width=1.0, closed=True, fill="white")
    c.circle((x - 0.18, y + 0.17), 0.12, color="ink", width=0.9, fill="white")
    c.circle((x + 0.02, y - 0.1), 0.03, color="ink", width=0.8, fill="ink")
    c.spline([(x - 1.0, y - 0.28), (x - 1.25, y - 0.38), (x - 1.3, y - 0.1), (x - 1.42, y - 0.05)], color="ink", width=0.9)
    tube(c, x + 0.75, y - 0.55, h=1.5, r=0.22)
    thread(c, x + 0.75, y - 0.3, h=0.6, a=0.1)


def medal(c, x, y):
    c.polygon([(x - 0.35, y + 0.75), (x - 0.05, y + 0.75), (x + 0.2, y + 0.2), (x - 0.12, y + 0.2)], fill="white", width=1.0)
    c.polygon([(x + 0.35, y + 0.75), (x + 0.05, y + 0.75), (x - 0.2, y + 0.2), (x + 0.12, y + 0.2)], fill="white", width=1.0)
    c.circle((x, y - 0.15), 0.52, color="ink", width=1.1, fill="white")
    c.circle((x, y - 0.15), 0.42, color="muted", width=0.7)
    for dx in (-0.2, 0, 0.2):
        c.circle((x + dx, y - 0.15), 0.07, color="ink", width=0.8, fill="accent")


STOPS = [(lambda c, x, y: bandage(c, x, y, 0.62), ["Old bandages"]),
         (mice, ["Mice and a tube"]),
         (lambda c, x, y: film(c, x, y, 1.35), ["The photograph"]),
         (lambda c, x, y: helix(c, x, y - 0.75, turns=1.5, r=0.36, pitch=1.0, wide=1.8), ["The model"]),
         (lambda c, x, y: letters(c, x, y), ["The first word"]),
         (medal, ["The prize"])]


@figure("f9-08-chapter-map", size=(w(1), 2.5), aspect="equal",
        alt="A path with six numbered stops from left to right, each with a small icon: old bandages, mice and a tube, the"
            " photograph, the model, the first word, the prize.")
def chapter_map(c):
    c.view(0, 15.87, 0, 7.5)
    c.path([(0.4, 3.75), (15.5, 3.75)], color="muted", width=1.2, arrow="->")
    for k, (icon, title) in enumerate(STOPS):
        x = 1.7 + 2.45 * k
        up = k % 2 == 0
        c.circle((x, 3.75), 0.34, color="ink", width=1.1, fill="white")
        c.text((x, 3.75), str(k + 1), pos="center", size="footnotesize", color="ink")
        icon(c, x, 5.3 if up else 2.3)
        words(c, x, 6.75 if up else 0.9, title)

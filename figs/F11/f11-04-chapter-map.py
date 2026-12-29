"""F11, Chapter 4, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_04 import CODE, box, bubble, hx, mid, tint, tube, w, walker  # noqa: F401
from bhb.figlib import figure

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("the form",), ("say it", "back"), ("a number",), ("free to", "say no"), ("a child", "is asked"),
         ("kept for", "years")]
STEP = 0.885


@figure("f11-04-chapter-map", size=(w(1), 2.45), aspect="equal",
        alt="At the top a bar with five parts: thinking, people, other living things, safety and misuse, acting. "
            "The part people is marked: you are here. Below, a path with six stops. The form: a stack of pages. "
            "Say it back: two speech bubbles. A number: thirteen dots, two of them full. Free to say no: an open "
            "door. A child is asked: a tall and a small figure. Kept for years: a tube with a label.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        c.path([(x, 2.55), (x + width, 2.55), (x + width, 2.85), (x, 2.85)], closed=True, color="ink", width=1.0,
               fill=tint("ink", 0.75) if k == 1 else "white")
        mid(c, x + width / 2, 2.7, name)
        x += width
    c.path([(1.235, 2.41), (1.325, 2.51), (1.415, 2.41)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, 1.325, 2.3, "you are here")
    y, xs = 1.55, [0.45 + STEP * k for k in range(6)]
    c.segment((xs[0], 1.3), (xs[5], 1.3), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 1.3), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 1.3, str(k + 1))
        for i, line in enumerate(STOPS[k]):
            mid(c, x, 1.05 - 0.165 * i, line)
    for k in range(4):                                         # a stack of pages
        d = 0.035 * k
        box(c, xs[0] - 0.2 + d, y + d, xs[0] + 0.1 + d, y + 0.38 + d, fill="white", width=0.8)
    for k in range(4):
        c.segment((xs[0] - 0.05, y + 0.18 + 0.07 * k), (xs[0] + 0.16, y + 0.18 + 0.07 * k), color="muted", width=0.7)
    bubble(c, xs[1] - 0.3, y + 0.24, xs[1] + 0.05, y + 0.47, tail=0.08)
    bubble(c, xs[1] - 0.05, y + 0.06, xs[1] + 0.3, y + 0.29, tail=0.08)
    for k in range(13):
        i, j = k % 5, k // 5
        c.circle((xs[2] - 0.24 + 0.12 * i, y + 0.36 - 0.13 * j), 0.042, color="ink", width=0.8,
                 fill="ink" if k < 2 else "white")
    box(c, xs[3] - 0.17, y, xs[3] + 0.13, y + 0.48, width=1.0, fill=tint("ink", 0.8))   # an open door
    c.path([(xs[3] - 0.17, y), (xs[3] - 0.32, y - 0.07), (xs[3] - 0.32, y + 0.42), (xs[3] - 0.17, y + 0.48)],
           closed=True, color="ink", width=1.0, fill="white")
    c.circle((xs[3] - 0.285, y + 0.18), 0.015, color="ink", width=0.7, fill="ink")
    walker(c, xs[4] - 0.13, y - 0.02, 0.75)
    walker(c, xs[4] + 0.14, y - 0.02, 0.5, cloth=0.3)
    tube(c, xs[5], y, h=0.4, r=0.08)

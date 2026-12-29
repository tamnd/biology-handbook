"""F11, Chapter 5, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_05 import CODE, bars, box, door, letter, mid, padlock, w  # noqa: F401
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("a surname", "in the data"), ("how few", "markers"), ("a cousin", "never met"), ("who may", "use it"),
         ("tell the", "family?"), ("the", "promise")]
STEP = 0.885


@figure("f11-05-chapter-map", size=(w(1), 2.75), aspect="equal",
        alt="At the top a bar of the five parts of the volume: thinking, people, other living things, safety "
            "and misuse, acting. The second part is filled and marked, you are here. Below, six stops on a "
            "path. A surname in the data: a list. How few markers: short bars. A cousin: a small family tree."
            " Who may use it: a door. Tell the family: a letter. The promise: a padlock. Brackets read: one "
            "person, other people, what holds.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        box(c, x, 2.55, x + width, 2.85, fill=tint("ink", 0.75) if k == 1 else "white")
        mid(c, x + width / 2, 2.7, name)
        x += width
    here = 1.325
    c.path([(here - 0.09, 2.41), (here, 2.51), (here + 0.09, 2.41)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, here, 2.3, "you are here")
    y = 1.72
    xs = [0.45 + STEP * k for k in range(6)]
    c.segment((xs[0], 1.36), (xs[5], 1.36), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 1.36), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 1.36, str(k + 1))
        for i, line in enumerate(STOPS[k]):
            mid(c, x, 1.12 - 0.165 * i, line)
    # 1: a list
    box(c, xs[0] - 0.2, y - 0.16, xs[0] + 0.2, y + 0.3, fill="white")
    for k in range(4):
        c.segment((xs[0] - 0.14, y + 0.21 - 0.095 * k), (xs[0] - 0.08, y + 0.21 - 0.095 * k), color="ink", width=1.4)
        c.segment((xs[0] - 0.03, y + 0.21 - 0.095 * k), (xs[0] + 0.14, y + 0.21 - 0.095 * k), color="muted", width=1.2)
    # 2: short bars
    bars(c, xs[1] - 0.24, y + 0.17, "10110", dx=0.1, h=0.17)
    bars(c, xs[1] - 0.24, y - 0.05, "10010", dx=0.1, h=0.17)
    # 3: a small family tree
    a = xs[2]
    c.segment((a - 0.16, y + 0.24), (a + 0.16, y + 0.24), color="ink", width=1.0)
    c.segment((a, y + 0.24), (a, y + 0.08), color="ink", width=1.0)
    c.segment((a - 0.2, y + 0.08), (a + 0.2, y + 0.08), color="ink", width=1.0)
    for d in (-0.2, 0.2):
        c.segment((a + d, y + 0.08), (a + d, y - 0.05), color="ink", width=1.0)
    box(c, a - 0.23, y + 0.17, a - 0.09, y + 0.31, fill=tint("series1", 0.4))
    c.circle((a + 0.16, y + 0.24), 0.075, color="ink", width=1.0, fill=tint("series1", 0.4))
    c.circle((a - 0.2, y - 0.06), 0.075, color="ink", width=1.0, fill=tint("series1", 0.4))
    box(c, a + 0.13, y - 0.13, a + 0.27, y + 0.01, fill=tint("series1", 0.4))
    # 4 to 6: a door, a letter, a padlock
    door(c, xs[3], y - 0.16, wide=0.26, high=0.46)
    letter(c, xs[4], y + 0.06, wide=0.42, high=0.28)
    padlock(c, xs[5], y - 0.13, s=0.34)
    for lo, hi, name in ((0, 1, "one person"), (2, 4, "other people"), (5, 5, "what holds")):
        c.brace((xs[hi] + 0.36, 0.76), (xs[lo] - 0.36, 0.76), name, math=False)

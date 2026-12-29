"""F11, Chapter 3, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_03 import CODE, box, clock, lens, mid, page, rule, w  # noqa: F401
from _f11_table import committee
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("one", "sentence"), ("five", "rules"), ("three", "questions"), ("a", "committee"), ("one", "morning"),
         ("blind", "spots")]
STEP = 0.885


@figure("f11-03-chapter-map", size=(w(1), 2.55), aspect="equal",
        alt="At the top a bar of five parts of the volume: thinking, people, other living things, safety and misuse, "
            "acting. The first is marked, you are here. Below, six numbered stops with a small drawing each: one "
            "sentence, a sheet with a lens; five rules, five squares; three questions, three question marks; a "
            "committee, three people at a table; one morning, a clock; blind spots, a page with a dashed empty place.")
def chapter_map(c):
    x, top = 0.015, 2.2
    for k, (name, width) in enumerate(PARTS):
        box(c, x, top, x + width, top + 0.3, fill=tint("ink", 0.75) if k == 0 else "white")
        mid(c, x + width / 2, top + 0.15, name)
        x += width
    c.path([(0.36, top - 0.14), (0.45, top - 0.04), (0.54, top - 0.14)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, 0.45, top - 0.25, "you are here")
    y = 1.24
    xs = [0.45 + STEP * k for k in range(6)]
    c.segment((xs[0], 0.72), (xs[5], 0.72), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 0.72), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 0.72, str(k + 1))
        mid(c, x, 0.36, STOPS[k])
    page(c, xs[0] - 0.24, y - 0.2, xs[0] + 0.12, y + 0.28, (0.1, 0.2, 0.3, 0.4))
    lens(c, xs[0] + 0.1, y + 0.05, 0.11, 0.12, fill="white")
    for k in range(5):
        rule(c, xs[1] - 0.28 + 0.14 * k, y - 0.08 + 0.09 * (k % 2), 0.055)
    for k in range(3):
        x = xs[2] - 0.24 + 0.24 * k
        page(c, x - 0.1, y - 0.14, x + 0.1, y + 0.16)
        mid(c, x, y + 0.01, "?")
    committee(c, 3, xs[3] - 0.38, xs[3] + 0.38, y - 0.24, 0.3)
    clock(c, xs[4], y + 0.02, 0.2)
    page(c, xs[5] - 0.2, y - 0.22, xs[5] + 0.2, y + 0.28, (0.32, 0.41))
    box(c, xs[5] - 0.12, y - 0.13, xs[5] + 0.12, y + 0.02, dash="dashed", width=1.1)

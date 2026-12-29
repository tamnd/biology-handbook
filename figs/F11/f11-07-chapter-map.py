"""F11, Chapter 7, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_07 import CODE, box, gift, lamp_and_chair, mid, post, ring, stone, tint, w  # noqa: F401
from bhb.figlib import figure

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("fourteen", "days on", "a line"), ("what people", "owe an", "embryo"), ("when the", "brain", "has died"),
         ("a gift", "of organs"), ("yes unless", "you said", "no"), ("care when", "cure is", "over")]
STEP = 0.885


@figure("f11-07-chapter-map", size=(w(1), 2.95), aspect="equal",
        alt="A bar of five parts of the volume, of which the second, people, is filled and marked, you are here. Below "
            "it six stops with small drawings: fourteen days on a line, what people owe an embryo, when the brain has "
            "died, a gift of organs, yes unless you said no, care when cure is over. A bracket under the first two "
            "reads the start, and one under the other four the end.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        c.path([(x, 2.55), (x + width, 2.55), (x + width, 2.85), (x, 2.85)], closed=True, color="ink", width=1.0,
               fill=tint("ink", 0.75) if k == 1 else "white")
        mid(c, x + width / 2, 2.7, name)
        x += width
    c.path([(1.235, 2.41), (1.325, 2.51), (1.415, 2.41)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, 1.325, 2.3, "you are here")
    y, xs = 1.75, [0.45 + STEP * k for k in range(6)]
    c.segment((xs[0], 1.36), (xs[5], 1.36), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 1.36), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 1.36, str(k + 1))
        for i, line in enumerate(STOPS[k]):
            mid(c, x, 1.12 - 0.165 * i, line)
    c.segment((xs[0] - 0.33, y - 0.06), (xs[0] + 0.33, y - 0.06), color="ink", width=1.2)    # the line of days
    for k in range(8):
        c.segment((xs[0] - 0.3 + 0.085 * k, y - 0.06), (xs[0] - 0.3 + 0.085 * k, y - 0.11), color="ink", width=0.8)
    post(c, xs[0] + 0.125, y - 0.06, y + 0.28)
    for i, kind in enumerate(("fact", "fact", "value")):
        a = xs[1] - 0.35 + 0.215 * i
        stone(c, a, y - 0.12, a + (0.18 if i < 2 else 0.27), y + (0.12 if i < 2 else 0.18), kind, 0.04)
    ring(c, xs[2], y + 0.04)
    gift(c, xs[3], y + 0.02)
    c.rounded_rect(xs[4] - 0.26, y - 0.13, xs[4] + 0.26, y + 0.24, 0.05, color="ink", width=1.0, fill="white")
    for i in range(2):
        h = y + 0.09 - 0.15 * i
        box(c, xs[4] - 0.18, h, xs[4] - 0.08, h + 0.1, width=0.9, fill="white")
        c.segment((xs[4] - 0.01, h + 0.05), (xs[4] + 0.18, h + 0.05), color="muted", width=1.2)
    lamp_and_chair(c, xs[5], y - 0.13, 0.9)
    c.brace((xs[1] + 0.38, 0.6), (xs[0] - 0.38, 0.6), "the start", math=False)
    c.brace((xs[5] + 0.38, 0.6), (xs[2] - 0.38, 0.6), "the end", math=False)

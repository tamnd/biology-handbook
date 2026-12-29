"""F7, Chapter 3, fig:f7-03-repeat-strip. From a stretch of repeats to a number, in four panels."""

import math

import numpy as np
from _f7_03 import CODE, PALE, SHADE, card, inch, say  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
BOX, END = 0.062, 0.14


def strand(c, x, y, n, h=0.09, box=BOX, end=END):
    """A piece of DNA: two dark ends and n repeats between them. x is the left end."""
    c.rounded_rect(x, y - h / 2, x + end, y + h / 2, 0.01, fill="ink", color="ink", width=0.5)
    for i in range(n):
        c.rounded_rect(x + end + i * box, y - h / 2, x + end + (i + 1) * box, y + h / 2, 0.004, fill=tint("accent", 0.6), color="ink", width=0.5)
    c.rounded_rect(x + end + n * box, y - h / 2, x + 2 * end + n * box, y + h / 2, 0.01, fill="ink", color="ink", width=0.5)


@figure(
    "f7-03-repeat-strip",
    size=(5.29, 2.05),
    alt=(
        "Four panels. 1: two strands, one from each parent, with six and nine small boxes between equal ends. 2: many "
        "copies of a short and a long piece. 3: a gel lane, with the short pieces lower than the long ones. 4: a trace "
        "with two peaks above the steps 6 and 9 of a ladder."
    ))
def repeat_strip(c):
    inch(c)
    w, h, step = 1.24, 1.78, 1.33
    for k, title in enumerate(("find", "copy", "sort", "compare")):
        x = k * step
        card(c, x, 0, x + w, h)
        c.text((x + 0.08, h - 0.15), rf"\strut\textbf{{{k + 1}}}", pos="right", gap=0)
        say(c, x + 0.24, h - 0.15, title, pos="right", gap=0)
    # 1, the two copies of the chromosome
    for y, n in ((1.12, 6), (0.52, 9)):
        c.segment((0.06, y), (w - 0.06, y), width=0.9)
        left = w / 2 - (n * BOX + 2 * END) / 2
        strand(c, left, y, n)
        c.label((w / 2, y - 0.05), f"{n}", pos="below", gap=3)
    # 2, copies
    for i in range(4):
        strand(c, step + 0.2, 1.36 - 0.13 * i, 6, h=0.075)
        strand(c, step + 0.2, 0.72 - 0.13 * i, 9, h=0.075)
    # 3, the gel
    x = 2 * step
    c.rounded_rect(x + 0.14, 0.12, x + 0.56, 1.5, 0.03, fill=PALE, color="ink", width=0.9)
    c.rounded_rect(x + 0.24, 1.38, x + 0.46, 1.44, 0.01, fill="ink", color="ink", width=0.5)
    for y, word in ((0.9, "long"), (0.42, "short")):
        c.segment((x + 0.22, y), (x + 0.48, y), width=3.6)
        say(c, x + 0.66, y, word, pos="right", gap=0)
    c.arrow((x + 0.35, 1.3), (x + 0.35, 1.02), color="muted", width=1.0)
    # 4, the trace above the ladder
    x = 3 * step + 0.13
    dx, base = 0.163, 0.62
    t = np.linspace(5, 11, 240)
    trace = [sum(math.exp(-(((u - m) / 0.17) ** 2)) for m in (6, 9)) for u in t]
    c.curve([(x + dx * (u - 5), base + 0.72 * v) for u, v in zip(t, trace, strict=True)], width=1.4)
    for n in range(5, 12):
        c.segment((x + dx * (n - 5), 0.4), (x + dx * (n - 5), 0.54), width=1.2 if n not in (6, 9) else 2.4)
        if n in (6, 9):
            c.label((x + dx * (n - 5), 0.4), f"{n}", pos="below", gap=3)

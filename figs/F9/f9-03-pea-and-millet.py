"""F9, Chapter 3, fig:f9-03-pea-and-millet. From one part of a pipe to a drop. The widths of seed and pea are 1 to 4.5."""

import math

from _f9_03 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

D = 0.98                 # width of a millet seed on the page
R = 4.5 * D / 2          # the pea, 4.5 times as wide
CX, CY = 2.55, 3.35
assert round(4.5 ** 3) == 91


def seed(c, x, y, r=D / 2):
    c.circle((x, y), r, color="ink", width=0.9, fill=tint("ink", 0.72))


@figure("f9-03-pea-and-millet", size=(w(1), 2.45), panels=3, cols=3, aspect="equal",
        alt="Panel a: a thin upright pipe in 30 parts, one of them red. Panel b: a large round pea with four and "
            "a half small millet seeds in a line across it. Panel c: a drop as large as the pea, filled with "
            "seeds, and the words 91 seeds.")
def steps(a, b, c):
    for p in (a, b, c):
        p.view(0, 5.1, 0, 6.4)
    h = 5.4 / 30
    rect(a, 1.2, 0.6, 1.75, 6.0, fill="white", color="ink", width=1.3)
    for k in range(1, 30):
        a.segment((1.2, 0.6 + k * h), (1.75, 0.6 + k * h), color="muted", width=0.6)
    rect(a, 1.2, 0.6 + 17 * h, 1.75, 0.6 + 18 * h, fill="accent", color="accent", width=0.8)
    words(a, 3.35, 0.6 + 17.5 * h, ["1 of 30 parts"], color="accent")
    a.segment((1.85, 0.6 + 17.5 * h), (2.2, 0.6 + 17.5 * h), color="accent", width=0.9)
    b.circle((CX, CY), R, color="ink", width=1.5, fill="white")
    for k in range(4):
        seed(b, CX - R + D * (k + 0.5), CY)
    half = [(CX + R - D / 2 + D / 2 * math.cos(math.radians(t)), CY + D / 2 * math.sin(math.radians(t))) for t in range(-90, 91, 10)]
    b.polygon(half, fill=tint("ink", 0.72), color="ink", width=0.9)
    words(b, CX, 0.55, ["4.5 seeds wide"], color="ink")
    c.circle((CX, CY), R, color="ink", width=1.5, fill="white")
    # Seeds as they lie in a cut through the drop: rows of a close packing that fit into the circle.
    dy = D * math.sqrt(3) / 2
    for j in range(-2, 3):
        for i in range(-3, 4):
            x, y = CX + D * (i + (0.5 if j % 2 else 0)), CY + j * dy
            if math.hypot(x - CX, y - CY) + D / 2 <= R + 0.05:
                seed(c, x, y, D / 2 - 0.02)
    words(c, CX, 0.55, ["91 seeds"], color="ink")
    a.caption, b.caption, c.caption = "count", "compare", "multiply"

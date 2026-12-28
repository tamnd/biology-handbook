"""F2, Chapter 16, fig:opening-plate. Rust, a browning apple and the haem of blood: three faces of one chemistry,
the move of electrons."""

import random

from _f2_16 import CODE, RUST, haem, oxygen, w  # noqa: F401
from _f2_kit import lines
from bhb.figlib import figure


def bar(c, x, y):
    """An iron bar with flakes of rust along its top."""
    a, b, d, h = 0.62, 0.17, 0.16, 0.3
    c.polygon([(x - a, y - h / 2), (x + a, y - h / 2), (x + a, y + h / 2), (x - a, y + h / 2)], fill="#9aa1aa", width=1.0)
    c.polygon([(x - a, y + h / 2), (x + a, y + h / 2), (x + a + d, y + h / 2 + b), (x - a + d, y + h / 2 + b)],
              fill="#b8bec6", width=1.0)
    c.polygon([(x + a, y - h / 2), (x + a + d, y - h / 2 + b), (x + a + d, y + h / 2 + b), (x + a, y + h / 2)],
              fill="#7e858e", width=1.0)
    rng = random.Random(5)
    for i in range(26):
        v = rng.uniform(0.1, 0.95)
        px, py = x - a + d * v + 0.045 * i + rng.uniform(0, 0.03), y + h / 2 + b * v
        s = rng.uniform(0.035, 0.07)
        c.polygon([(px - s, py), (px - 0.3 * s, py + 0.7 * s), (px + 0.8 * s, py + 0.5 * s), (px + s, py - 0.2 * s),
                   (px + 0.1 * s, py - 0.6 * s)], fill=RUST if i % 3 else "#e09a52", width=0.4)


def apple(c, x, y, s=1.0):
    """The half of a cut apple, seen on its pale face, with a brown patch."""
    def put(pts):
        return [(x + s * a, y + s * b) for a, b in pts]

    half = [(0.0, 0.4), (0.2, 0.5), (0.45, 0.42), (0.55, 0.1), (0.42, -0.3), (0.17, -0.48), (0.0, -0.43)]
    edge = half + [(-a, b) for a, b in half[-2:0:-1]]
    c.spline(put(edge), closed=True, fill="#f6ecc6", color="#b5443a", width=2.4)
    c.spline(put([(0.02, 0.24), (0.24, 0.33), (0.42, 0.2), (0.43, -0.03), (0.32, -0.26), (0.14, -0.2), (0.16, 0.02)]),
             closed=True, fill="#b98a55", color=None)
    c.path(put([(0.0, 0.38), (0.02, 0.52), (0.1, 0.64)]), color="#6b4a2b", width=2.0)
    c.spline(put([(0.0, 0.22), (0.12, 0.05), (0.0, -0.22), (-0.12, 0.05)]), closed=True, fill="#efe0ac", width=0.7)
    for k in (-1, 1):
        c.spline(put([(k * 0.045, 0.08), (k * 0.075, -0.01), (k * 0.04, -0.07), (k * 0.02, 0.0)]), closed=True,
                 fill="#5b3a22", width=0.4)


@figure("f2-16-opening-plate", size=(w(1), 2.3),
        alt="Three scenes in a row, each framed, joined below by one question. On the left, an iron bar with orange"
            " flakes of rust along its top, labelled iron rusts in the air. In the middle, an apple cut in half with a"
            " brown patch spreading across the pale cut face, labelled a cut apple browns. On the right, a flat haem"
            " ring with an iron atom at its centre and a small oxygen molecule bound just above it, labelled iron"
            " carries oxygen in blood. A line under all three reads what do they share? electrons that move from one"
            " substance to another.")
def opening(c):
    pitch = 1.76
    for i, words in enumerate((r"iron rusts\\in the air", r"a cut apple\\browns", r"iron carries\\oxygen in blood")):
        x = i * pitch
        c.rounded_rect(x - 0.82, -0.62, x + 0.82, 0.72, 0.06, color="muted", width=0.9, fill="#fbfaf7")
        lines(c, (x, -0.68), words, pos="below", gap=0)
    bar(c, -0.08, -0.02)
    apple(c, pitch, 0.0)
    haem(c, 2 * pitch, -0.12, 0.72, iron=0.1, nitrogen=0.05)
    c.segment((2 * pitch, -0.02), (2 * pitch, 0.2), width=1.2)
    oxygen(c, 2 * pitch, 0.27, 0.09)
    c.text((pitch, -1.12), "what do they share? electrons that move from one substance to another", pos="below",
           color="accent")

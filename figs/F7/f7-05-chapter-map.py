"""F7, Chapter 5, fig:f7-05-chapter-map. The six sections in three rows."""

import math

from _f7_05 import CODE, MUD, SAND, SILT, TEA, WATER, Tube, card, inch, lines, spun  # noqa: F401
from bhb.figlib import figure, tint

W, H = 1.36, 0.98


def jar(c, x, y):
    c.rounded_rect(x - 0.24, y - 0.26, x + 0.24, y + 0.2, 0.03, fill=TEA, color=None)
    c.rounded_rect(x - 0.24, y - 0.26, x + 0.24, y - 0.04, 0.03, fill=SILT, color=None)
    c.rounded_rect(x - 0.24, y - 0.26, x + 0.24, y - 0.14, 0.03, fill=SAND, color=None)
    c.rounded_rect(x - 0.24, y - 0.26, x + 0.24, y + 0.28, 0.03, color="ink", width=1.0)
    c.arrow((x + 0.42, y + 0.2), (x + 0.42, y - 0.24), color="accent", width=1.1)


def turn(c, x, y):
    c.arc((x, y - 0.02), 0.27, 40, 330, color="muted", width=0.8, arrow="->")
    c.point((x, y - 0.02), r=2)
    c.rounded_rect(x + 0.09, y - 0.08, x + 0.42, y + 0.04, 0.05, fill=WATER, color="ink", width=0.9)
    c.rounded_rect(x + 0.34, y - 0.08, x + 0.42, y + 0.04, 0.04, fill="accent", color=None)


def radii(c, x, y):
    for dx, r in ((-0.36, 0.12), (0.18, 0.29)):
        c.circle((x + dx, y - 0.01), r, fill=tint("muted", 0.88), color="ink", width=0.9)
        c.arrow((x + dx, y - 0.01), (x + dx + r, y - 0.01), color="accent", width=1.1)


def four(c, x, y):
    for k, (p, liquid) in enumerate(((0.32, "#EBCFA6"), (0.24, "#F2E1C6"), (0.17, "#F7EFDF"), (0.11, WATER))):
        spun(c, x - 0.44 + 0.27 * k, y - 0.25, 0.17, 0.52, p, liquid=liquid, lump="accent", cone=0.4)


def layers(c, x, y):
    t = Tube(x, y - 0.27, 0.24, 0.56, round_=True)
    for k in range(8):
        t.fill(c, 0.52 - 0.065 * (k + 1), 0.52 - 0.065 * k, tint("muted", 0.93 - 0.06 * k))
    t.fill(c, 0.33, 0.38, "accent")
    t.fill(c, 0.15, 0.2, "ink")
    t.draw(c, color="ink", width=1.0)


def bars(c, x, y):
    c.segment((x - 0.45, y - 0.25), (x + 0.45, y - 0.25), width=0.9)
    left = x - 0.42
    for w, h in ((0.12, 0.05), (0.2, 0.09), (0.07, 0.5), (0.18, 0.1), (0.26, 0.04)):
        c.polygon([(left, y - 0.25), (left + w, y - 0.25), (left + w, y - 0.25 + h), (left, y - 0.25 + h)], fill=tint("accent", 0.55), color="accent", width=0.8)
        left += w


ROWS = [
    ("The|force", [("1", "mud in a jar", jar), ("2", "times gravity", turn), ("3", "which radius", radii)]),
    ("The|sorting", [("4", "four spins", four), ("5", "a gradient", layers)]),
    ("The|judging", [("6", "how pure", bars)]),
]


@figure(
    "f7-05-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "A map with six numbered boxes in three rows. The force: 1 mud in a jar, 2 times gravity, 3 which radius. The "
        "sorting: 4 four spins, 5 a gradient. The judging: 6 how pure."
    ))
def chapter_map(c):
    inch(c)
    assert math.isclose(W + 0.08, 1.44)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        lines(c, (-0.02, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.52 + i * 1.44
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.09)
            c.text((x, y - H / 2 + 0.12), r"\strut " + words)
    for x, y in ((1.52, 0), (2.96, 0), (1.52, -1.2)):
        c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)

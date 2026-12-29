"""F7, Chapter 1, fig:f7-01-chain-strip. The six steps from a living cell to a number, each with its doubt."""

import numpy as np
from _f7_01 import CODE, PALE, X, band, card, flask, gel, head, inch, say, tube, yeast  # noqa: F401
from bhb.figlib import tint
from bhb.figlib import figure

PANELS = 6
W, H = 1.72, 1.7


def sample(c, x, y):
    flask(c, x - 0.24, y - 0.42, 0.88, cells=16, seed=5)
    c.arrow((x + 0.06, y - 0.2), (x + 0.38, y - 0.2), width=1.1)
    c.circle((x + 0.56, y - 0.2), 0.15, fill="#F4EBD3", color="ink", width=0.9)
    for dx, dy in ((-0.05, 0.05), (0.06, -0.02), (-0.03, -0.07)):
        c.circle((x + 0.56 + dx, y - 0.2 + dy), 0.026, fill="#EFE0B9", color="ink", width=0.6)


def opened(c, x, y):
    yeast(c, x - 0.16, y, 0.4, bud=False, gap=(-28, 28), dots=7, seed=3)
    rng = np.random.default_rng(8)
    for k in range(9):
        p = (x + 0.29 + 0.13 * (k % 3) + rng.uniform(-0.03, 0.03), y - 0.17 + 0.17 * (k // 3) + rng.uniform(-0.03, 0.03))
        c.circle(p, 0.02 if k % 3 else 0.026, fill="series1" if k % 2 == 0 else tint("muted", 0.3), color=None)


def part(c, x, y):
    tube(c, x - 0.1, y - 0.45, 0.88, 0.7, pellet=0.2)
    c.segment((x + 0.08, y - 0.04), (x + 0.24, y - 0.04), color="muted", width=0.7)
    say(c, x + 0.26, y - 0.04, "keep", pos="right", gap=0)
    c.segment((x + 0.0, y - 0.36), (x + 0.24, y - 0.36), color="muted", width=0.7)
    say(c, x + 0.26, y - 0.36, "rubble", pos="right", gap=0)


def apart(c, x, y):
    gel(c, x - 0.46, y - 0.45, 0.92, 0.94, lanes=4, x_bands=(100, 84, 297, 289))


def shine(c, x, y):
    c.rounded_rect(x - 0.46, y - 0.45, x + 0.46, y + 0.49, 0.02, fill=PALE, color="ink", width=0.9)
    for k, v in enumerate((100, 84, 297, 289)):
        dx = -0.33 + 0.22 * k
        for h in (0.34, 0.02, -0.12, -0.26, -0.36):
            band(c, x + dx, y + h, 0.16, 0.22, "muted", 0.022)
        band(c, x + dx, y + 0.17, 0.16, v / 330, "series1", 0.06)


def read(c, x, y):
    top = y - 0.42 + 0.86 * X[3] / 400
    band(c, x - 0.42, top, 0.36, X[3] / 330, "series1", 0.13)
    c.arrow((x - 0.2, top), (x + 0.1, top), width=1.1)
    x0, y0, h = x + 0.24, y - 0.42, 0.86
    for k in range(9):
        c.segment((x0, y0 + h * k / 8), (x0 + (0.1 if k % 2 == 0 else 0.06), y0 + h * k / 8), width=0.8)
    c.segment((x0, y0), (x0, y0 + h), width=1.0)
    for k in (0, 2, 4):
        c.label((x0 + 0.1, y0 + h * k / 4), f"{100 * k}", pos="right", gap=2, size="footnotesize", tick=True)
    c.polygon([(x0 - 0.015, y0 + h * 297 / 400), (x0 - 0.11, y0 + h * 297 / 400 + 0.045), (x0 - 0.11, y0 + h * 297 / 400 - 0.045)], fill="series1", color="series1", width=0.4)


STEPS = (("1 Take a sample", sample, "not like the whole"), ("2 Open the cells", opened, "some stay shut"),
         ("3 Take a part", part, "some X thrown away"), ("4 Separate", apart, "two run together"),
         ("5 Make it visible", shine, "the wrong one shines"), ("6 Read a number", read, "the scale is full"))


@figure(
    "f7-01-chain-strip",
    size=(5.33, 3.55),
    alt=(
        "Six panels. 1: a flask with cells and a drop taken from it. 2: a yeast cell with a broken wall and molecules "
        "coming out. 3: a tube with rubble at the bottom and clear liquid above. 4: a gel with bands from top to bottom. "
        "5: one band is dark blue and the others are pale. 6: the dark band beside a scale. Below each stands a doubt: "
        "not like the whole, some stay shut, thrown away, run together, wrong one shines, scale is full."
    ))
def chain_strip(c):
    inch(c)
    for k, (title, draw, doubt) in enumerate(STEPS):
        x, y = (k % 3) * (W + 0.07), -(k // 3) * (H + 0.08)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        head(c, x, y + H / 2 - 0.15, title)
        draw(c, x, y - 0.02)
        say(c, x, y - H / 2 + 0.14, r"\textit{" + doubt + "}")

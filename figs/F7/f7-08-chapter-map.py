"""F7, Chapter 8, fig:f7-08-chapter-map. Eight sections in three rows."""

import numpy as np
from _f7_08 import BLUE, CODE, GLASS, GREEN, LAMP, PALE, RED, VIOLET, card, cup, cuvette, inch, lines, say, water, wave  # noqa: F401
from bhb.figlib import figure

W, H = 1.4, 0.92


def dark(c, x, y):
    for k in range(3):
        cup(c, x - 0.36 + 0.36 * k, y - 0.17, 0.3 * k, 0.3, 0.36)


def share(c, x, y):
    for k in range(4):
        c.rounded_rect(x - 0.42 + 0.22 * k, y - 0.2, x - 0.26 + 0.22 * k, y - 0.2 + 0.42 / 2**k, 0.01, fill=LAMP, color="ink", width=0.7)


def bend(c, x, y):
    c.polyline([(x - 0.42, y + 0.24), (x - 0.42, y - 0.2), (x + 0.44, y - 0.2)], width=0.8)
    c.segment((x - 0.42, y - 0.2), (x + 0.16, y + 0.24), color="muted", width=0.8, dash="dashed")
    t = np.linspace(0, 0.84, 20)
    c.polyline(np.stack([x - 0.42 + t, y - 0.2 + 0.3 * np.tanh(2.5 * t)], axis=1), width=1.4)


def phone(c, x, y):
    c.rounded_rect(x - 0.4, y - 0.22, x - 0.16, y + 0.24, 0.03, fill=PALE, color="ink", width=0.9)
    c.circle((x - 0.28, y + 0.14), 0.035, fill="white", color="ink", width=0.7)
    c.segment((x - 0.1, y), (x + 0.1, y), color="muted", width=0.8, dash="dashed")
    cup(c, x + 0.32, y - 0.17, 0.4, 0.34, 0.38)


def two(c, x, y):
    t = np.linspace(-0.42, 0.42, 40)
    for at, tall, col in ((-0.1, 0.4, "ink"), (0.12, 0.2, "muted")):
        c.polyline(np.stack([x + t, y - 0.2 + tall * np.exp(-(((t - at) / 0.13) ** 2))], axis=1), color=col, width=1.2)
    c.segment((x - 0.42, y - 0.2), (x + 0.42, y - 0.2), width=0.8)


def back(c, x, y):
    cuvette(c, x, y - 0.22, 0.02, 0.22, 0.44)
    wave(c, x - 0.52, x - 0.14, y, 0.11, BLUE, 0.04, 1.0)
    wave(c, x + 0.14, x + 0.54, y, 0.15, GREEN, 0.04, 1.0)


def jelly(c, x, y):
    t = np.linspace(0, np.pi, 20)
    c.polygon(np.stack([x + 0.3 * np.cos(t), y + 0.02 + 0.22 * np.sin(t)], axis=1), fill="#EEF3F6", color="ink", width=0.9)
    for u in np.linspace(-0.27, 0.27, 9):
        c.circle((x + u, y + 0.01), 0.018, fill=GREEN, color=GREEN, width=0.2)
        c.segment((x + u, y - 0.02), (x + 1.1 * u, y - 0.23), color="muted", width=0.5)


def scales(c, x, y):
    c.circle((x - 0.38, y - 0.12), 0.035, fill=GREEN, color="ink", width=0.6)
    cuvette(c, x - 0.12, y - 0.17, 0.4, 0.14, 0.26, 0.8)
    c.polygon([(x + 0.1, y + 0.18), (x + 0.5, y + 0.18), (x + 0.4, y - 0.2), (x + 0.2, y - 0.2)], fill=water(0.6), color="ink", width=0.7)


ROWS = [
    ("Measure|the dark", [("1", "the dark cup", dark), ("2", "equal shares", share), ("3", "the bent line", bend)]),
    ("Use it", [("4", "a phone", phone), ("5", "260 and 280", two)]),
    ("Light that|comes back", [("6", "blue in, green out", back), ("7", "the jellyfish", jelly), ("8", "small and large", scales)]),
]


@figure(
    "f7-08-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "A map with eight numbered boxes in three rows. Measure the dark: 1 the dark cup, with three cups, 2 equal "
        "shares, with four bars that halve, 3 the bent line, with a curve that leaves a straight line. Use it: 4 a "
        "phone, before a cup, 5 260 and 280, with two peaks. Light that comes back: 6 blue in, green out, with a "
        "short wave in and a longer wave out, 7 the jellyfish, with green dots on its rim, 8 small and large, with "
        "a cell, a cup and a lake. Arrows lead from each row to the next."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.17
        lines(c, (-0.02, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.52 + i * 1.48
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.1)
            say(c, x, y - H / 2 + 0.13, words)
        if k < 2:
            for x in (1.52, 3.0):
                c.arrow((x, y - H / 2 - 0.03), (x, y - 1.17 + H / 2 + 0.03), color="muted", width=1.2)

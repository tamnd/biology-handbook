"""F7, Chapter 8, fig:f7-08-summary. Four panels: shares, the straight part, two colours, light back."""

import numpy as np
from _f7_08 import BLUE, CODE, GREEN, LAMP, card, cuvette, inch, say, water, wave  # noqa: F401
from bhb.figlib import figure

W, H = 2.55, 1.35


@figure(
    "f7-08-summary",
    size=(5.29, 3.2),
    alt=(
        "Four panels. Equal shares: four bars that halve. Straight, then bent: a line that flattens at the top, with "
        "its lower part marked. Two colours: a high curve and a low curve with two dashed lines. Light back: a short "
        "blue wave goes into a cup and a longer green wave comes out."
    ))
def summary(c):
    inch(c)

    def box(i, j, words):
        x, y = i * (W + 0.12), -j * (H + 0.12)
        card(c, x, y, x + W, y + H)
        say(c, x + W / 2, y + 0.16, words)
        return x, y

    x, y = box(0, 0, "equal shares")
    for k in range(4):
        c.rounded_rect(x + 0.55 + 0.4 * k, y + 0.36, x + 0.83 + 0.4 * k, y + 0.36 + 0.82 / 2**k, 0.01, fill=LAMP, color="ink", width=0.8)
    x, y = box(1, 0, "straight, then bent")
    c.polyline([(x + 0.5, y + 1.22), (x + 0.5, y + 0.36), (x + 2.1, y + 0.36)], width=0.8)
    t = np.linspace(0, 3.4, 60)
    shown = -np.log10((10.0**-t + 0.01) / 1.01)
    p = np.stack([x + 0.5 + 0.45 * t, y + 0.36 + 0.4 * shown], axis=1)
    c.polyline(p, color="muted", width=1.2)
    c.polyline(p[t <= 1.05], color="ink", width=2.8)
    x, y = box(0, 1, "two colours")
    c.segment((x + 0.4, y + 0.36), (x + 2.15, y + 0.36), width=0.8)
    u = np.linspace(-0.85, 0.85, 60)
    for at, tall, col, dash in ((-0.18, 0.75, "ink", "solid"), (0.22, 0.25, "muted", "solid")):
        c.polyline(np.stack([x + 1.27 + u, y + 0.36 + tall * np.exp(-(((u - at) / 0.32) ** 2))], axis=1), color=col, width=1.6)
    for at in (-0.2, 0.22):
        c.segment((x + 1.27 + at, y + 0.36), (x + 1.27 + at, y + 1.2), color="muted", width=0.8, dash="dashed")
    x, y = box(1, 1, "light back")
    cuvette(c, x + 1.27, y + 0.4, 0.03, 0.42, 0.78)
    wave(c, x + 0.25, x + 1.0, y + 0.72, 0.17, BLUE, 0.07, 1.5)
    wave(c, x + 1.54, x + 2.35, y + 0.72, 0.24, GREEN, 0.07, 1.5)

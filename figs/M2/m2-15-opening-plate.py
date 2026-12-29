"""M2, Chapter 15, fig:m2-15-opening-plate. One evening, one night, one morning."""

import numpy as np
from _m2_15 import card, clock, inch, lines, liver, moon
from bhb.figlib import figure, tint

SKIN = "#5C6673"


def supper(c, x, y):
    c.segment((x - 0.62, y - 0.18), (x + 0.62, y - 0.18), width=2.2)
    for s in (-1, 1):
        c.segment((x + s * 0.5, y - 0.18), (x + s * 0.5, y - 0.62), width=1.6)
    t = np.radians(np.linspace(180, 360, 30))
    bowl = np.stack([x + 0.26 * np.cos(t), y + 0.05 + 0.2 * np.sin(t)], axis=1)
    c.polygon(bowl, fill=tint("water", 0.7), color="ink", width=1.1)
    c.spline([(x - 0.24, y + 0.05), (x - 0.14, y + 0.14), (x, y + 0.18), (x + 0.14, y + 0.14), (x + 0.24, y + 0.05)], fill="white", color="ink", width=1.0)
    for dx in (-0.1, 0.02, 0.13):
        c.spline([(x + dx, y + 0.24), (x + dx + 0.03, y + 0.31), (x + dx - 0.02, y + 0.38), (x + dx + 0.02, y + 0.45)], color="muted", width=0.8)


def sleeper(c, x, y):
    c.rounded_rect(x - 0.72, y - 0.5, x + 0.72, y - 0.3, 0.04, fill="white", color="ink", width=1.1)
    for s in (-1, 1):
        c.segment((x + s * 0.62, y - 0.5), (x + s * 0.62, y - 0.62), width=1.6)
    c.rounded_rect(x - 0.68, y - 0.3, x - 0.32, y - 0.19, 0.05, fill="#EEF0F3", color="ink", width=0.9)
    c.circle((x - 0.46, y - 0.08), 0.12, n=36, fill=SKIN, color=SKIN, width=0.8)
    c.spline([(x - 0.33, y - 0.3), (x - 0.3, y - 0.1), (x - 0.1, y + 0.0), (x + 0.2, y - 0.04), (x + 0.5, y - 0.12), (x + 0.69, y - 0.12), (x + 0.7, y - 0.3)],
             fill=tint("water", 0.55), color="ink", width=1.1)
    c.segment((x - 0.33, y - 0.3), (x + 0.7, y - 0.3), width=1.1)


def runner(c, x, y):
    """A person who runs to the right, after the end of a bus."""
    c.circle((x - 0.18, y + 0.3), 0.09, n=36, fill=SKIN, color=SKIN, width=0.8)
    for pts, w in (([(-0.24, 0.18), (-0.34, -0.12)], 6.5), ([(-0.34, -0.12), (-0.14, -0.26), (-0.22, -0.52), (-0.13, -0.53)], 4.0),
                   ([(-0.34, -0.12), (-0.42, -0.36), (-0.66, -0.38), (-0.67, -0.31)], 4.0), ([(-0.24, 0.16), (-0.08, 0.0), (0.06, 0.1)], 3.0),
                   ([(-0.25, 0.16), (-0.46, 0.08), (-0.54, -0.08)], 3.0)):
        c.path([(x + a, y + b) for a, b in pts], color=SKIN, width=w)
    c.path([(x + 0.72, y + 0.45), (x + 0.24, y + 0.45), (x + 0.2, y + 0.41), (x + 0.2, y - 0.42), (x + 0.72, y - 0.42)], color="ink", width=1.3)
    c.path([(x + 0.72, y + 0.33), (x + 0.3, y + 0.33), (x + 0.3, y + 0.04), (x + 0.72, y + 0.04)], color="ink", width=1.0, fill=tint("water", 0.75))
    c.circle((x + 0.52, y - 0.43), 0.11, n=36, fill="#59616D", color="ink", width=1.0)
    c.segment((x - 0.72, y - 0.56), (x + 0.72, y - 0.56), color="muted", width=1.0)


@figure(
    "m2-15-opening-plate",
    size=(5.24, 3.31),
    alt=(
        "Three scenes side by side. On the left a table with a bowl and a clock that shows seven. In the middle a person asleep"
        " under a blanket, with a moon, and a clock that shows three. On the right a person who runs after a bus, and a clock"
        " that shows eight. Under each scene the liver is drawn: on the left an arrow runs from the blood into it, in the middle"
        " and on the right an arrow runs out of it."
    ))
def plate(c):
    inch(c)
    for k, (hour, scene) in enumerate(((7, supper), (3, sleeper), (8, runner))):
        x = 1.8 * k
        card(c, x - 0.86, 0.0, x + 0.86, 1.75)
        clock(c, (x - 0.6, 1.49), hour, 0.18)
        if k == 1:
            moon(c, (x + 0.55, 1.47))
        scene(c, x, 0.72)
        liver(c, (x - 0.05, -0.66))
        c.rounded_rect(x - 0.86, -1.42, x + 0.86, -1.22, 0.1, fill="#F6D9D5", color="#A2463D", width=0.9)
        p, q = (x - 0.12, -1.18), (x - 0.12, -0.74)
        c.path([p, q] if k == 0 else [q, p], color="accent", width=3.0, arrow="->", layer=6)
        lines(c, (x + 0.42, -0.98), "takes" if k == 0 else "gives")
    c.text((0, -0.22), "liver")
    c.text((0, -1.56), "blood")

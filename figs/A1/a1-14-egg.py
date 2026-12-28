"""A1, Chapter 14, fig:a1-14-egg (05-a-wet-skin-and-an-egg-with-a-pond.md). An egg of the land with its embryo and its skins."""

import numpy as np

from _a1_14 import CLEAR, CODE, SKIN, curve, lead, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.4


def shell(x, y, a, b, n=96):
    """An egg with its blunt end to the left."""
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.stack([x + a * np.cos(t), y + b * np.sin(t) * (1 - 0.13 * np.cos(t))], axis=1)


@figure("a1-14-egg", size=(W, H), aspect="equal",
        alt="An egg cut along its length, with the embryo inside. The embryo lies in a clear space with fluid, enclosed by a thin skin, the amnion. From its belly hang two bags: a large one"
            " with yolk and a smaller one for waste. An outer skin runs round all of them, close under the shell. An arrow for oxygen goes in through the shell and an arrow for carbon"
            " dioxide goes out.")
def egg(c):
    c.view(0, W, 0, H)
    x, y = 2.6, 1.72
    c.polygon(shell(x, y, 1.4, 1.1), fill="white", color="ink", width=2.6)
    c.polygon(shell(x + 0.0, y + 0.03, 1.2, 0.92), fill=tint("muted", 0.9), color="ink", width=1.0)
    # the yolk sac and the bag for waste, both joined to the belly
    yolk = sh.union([oval(x - 0.35, y - 0.4, 0.62, 0.42), sh.tube(curve([(x - 0.12, y - 0.1), (x - 0.02, y + 0.12)]), 0.13)], grain=0.02)
    c.polygon(yolk, fill=tint("membrane", 0.35), color="ink", width=0.9)
    waste = sh.union([oval(x + 0.7, y - 0.24, 0.3, 0.32), sh.tube(curve([(x + 0.5, y - 0.12), (x + 0.28, y + 0.06), (x + 0.12, y + 0.16)]), 0.1)], grain=0.02)
    c.polygon(waste, fill=tint("muted", 0.6), color="ink", width=0.9)
    c.polygon(oval(x - 0.02, y + 0.42, 0.68, 0.42, n=80), fill=tint("water", 0.72), color="accent", width=1.8)
    # the embryo, curled, with a large head and an eye
    body = curve([(x + 0.36, y + 0.42), (x + 0.3, y + 0.62), (x + 0.02, y + 0.66), (x - 0.22, y + 0.5)])
    parts = [sh.tube(body, np.linspace(0.07, 0.22, len(body))), oval(x - 0.31, y + 0.4, 0.16, 0.15), sh.tube(curve([(x + 0.36, y + 0.45), (x + 0.34, y + 0.3), (x + 0.24, y + 0.24)]), 0.05),
             sh.tube(curve([(x - 0.02, y + 0.6), (x - 0.06, y + 0.4), (x - 0.02, y + 0.32)]), 0.08), sh.tube(curve([(x + 0.2, y + 0.6), (x + 0.14, y + 0.42), (x + 0.18, y + 0.34)]), 0.08),
             sh.tube(curve([(x + 0.05, y + 0.58), (x + 0.05, y + 0.14)]), 0.055)]
    c.polygon(sh.union(parts, grain=0.012), fill=SKIN, color="ink", width=0.9)
    c.circle((x - 0.33, y + 0.42), 0.045, fill="ink", color=None, n=20)
    say(c, 0.05, 3.2, ["amnion,", "a pond of its own"], pos="right")
    lead(c, (0.72, 3.18), (1.7, 3.18), (x - 0.5, y + 0.74))
    say(c, 3.1, 3.2, "embryo", pos="right")
    lead(c, (3.07, 3.18), (2.82, 3.18), (x + 0.12, y + 0.68))
    say(c, 0.05, 1.42, ["yolk sac,", "food"], pos="right")
    lead(c, (0.98, 1.41), (x - 0.75, y - 0.38))
    say(c, W - 0.05, 1.42, ["allantois,", "waste and gas"], pos="left")
    lead(c, (4.45, 1.44), (x + 0.92, y - 0.28))
    say(c, W - 0.05, 0.78, "chorion, gas", pos="left")
    lead(c, (4.32, 0.8), (x + 0.93, y - 0.53))
    say(c, W - 0.05, 0.3, "shell", pos="left")
    lead(c, (4.82, 0.3), (3.9, 0.3), (x + 0.75, y - 0.88))
    say(c, 0.05, 0.5, "white", pos="right")
    lead(c, (0.7, 0.5), (1.35, 0.5), (x - 0.72, y - 0.89))
    c.arrow((4.52, 2.55), (3.42, 2.2), color="muted", width=1.8)
    say(c, 4.56, 2.6, "oxygen", pos="right")
    c.arrow((3.5, 1.93), (4.52, 2.1), color="muted", width=1.8)
    say(c, 4.56, 2.12, ["carbon", "dioxide"], pos="right")

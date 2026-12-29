"""B1, Chapter 14, fig:b1-14-few-that-harm (06-most-microbes-do-no-harm.md). 400 dots for the named species of bacteria and archaea.

One dot is about 58 species. Coloured: 1,513 species known to have infected a person, 26 dots, of which 7 (fewer than three known cases) are rings."""

import random

from _b1_14 import FAINT, GREY, RED, box, say, w
from bhb.figlib import figure

W, H = w(1), 3.15
N, D = 20, 0.108


@figure("b1-14-few-that-harm", size=(W, H), aspect="equal",
        alt="A square field of 400 small dots, each for about 58 named species of bacteria and archaea. 26 dots are coloured: the species that are known to have infected a person. "
            "Of these, 7 are drawn as rings: fewer than three cases are known. Around the field lies a wide pale area without dots, with the words: species without a name, number unknown.")
def few(c):
    c.view(0, W, 0, H)
    base = 0.36
    c.rounded_rect(0.02, base, W - 0.02, H - 0.02, 0.10, fill=FAINT, color=None)
    x0, y0 = 0.42, base + (H - 0.02 - base - N * D) / 2
    box(c, x0 - 0.05, y0 - 0.05, x0 + N * D + 0.05, y0 + N * D + 0.05, color="muted")
    chosen = random.Random(14).sample(range(N * N), 26)
    for k in range(N * N):
        p = (x0 + D * (k % N + 0.5), y0 + D * (k // N + 0.5))
        if k in chosen[:7]:
            c.circle(p, 0.033, fill="white", color="accent", width=1.3)
        else:
            c.circle(p, 0.040 if k in chosen else 0.030, fill=RED if k in chosen else GREY, color=None)
    x = (x0 + N * D + W) / 2 + 0.02
    say(c, x, (H + base) / 2 + 0.12, "species without a name,")
    say(c, x, (H + base) / 2 - 0.09, "number unknown")
    c.circle((0.10, 0.15), 0.045, fill=RED, color=None)
    say(c, 0.20, 0.15, "known to have infected people", pos="right")
    c.circle((2.92, 0.15), 0.040, fill="white", color="accent", width=1.4)
    say(c, 3.02, 0.15, "fewer than three known cases", pos="right")

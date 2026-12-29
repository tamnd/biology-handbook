"""P1, Chapter 14, fig:p1-14-chilli (section 1). A chilli cut across (after the plate in Koehler's atlas of 1887), and one channel in the nerve ending of a mouse and of a hen."""

import numpy as np

from _p1_14 import capsaicin, channel, chilli_cut, head, hen, ion, lead, ray, say, sh, skin, w
from bhb.figlib import figure
from bhb.figlib.bio import bodies

PANELS = 2
W, H = w(1), 2.75


@figure("p1-14-chilli", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Panel a: a chilli fruit cut across, with a red wall, three hollow rooms, and white tissue in the middle that sends one arm to the wall between each two rooms. Pale flat "
            "seeds hang on the white tissue in each room. Panel b: two nerve endings, one of a mouse and one of a hen. In each the membrane has a channel. In the mouse capsaicin sits "
            "on the channel, the channel is open and ions flow in. In the hen the capsaicin does not fit, and the channel stays closed.")
def chilli(a, b):
    a.view(0, 2.6, 0, 2.45)
    b.view(0, 2.6, 0, 2.45)
    x, y, r = 1.30, 1.28, 0.86
    chilli_cut(a, x, y, r)
    say(a, 0.03, 2.30, "white tissue", pos="right")
    lead(a, (0.42, 2.18), (x - 0.13, y + 0.16))
    say(a, 2.57, 2.30, "seed", pos="left")
    lead(a, (2.40, 2.18), (x + 0.33, y + 0.47))
    say(a, 0.03, 0.16, "wall", pos="right")
    lead(a, (0.28, 0.28), ray((x, y), 215, 0.93 * r))
    say(a, 2.57, 0.16, "hollow room", pos="left")
    lead(a, (2.10, 0.28), (x + 0.16, y - 0.58))
    a.caption = "a chilli, cut across"
    for x, name in ((0.62, "mouse"), (1.98, "hen")):
        yes = name == "mouse"
        skin(b, x - 0.58, x + 0.58, 0.95, 0.30, gap=(x - 0.20, x + 0.20))
        channel(b, x, 0.95, 0.40, open_=yes, pocket=yes)
        if yes:
            capsaicin(b, x + 0.185, 0.97, 0.150)
            for p, q in ((x - 0.13, 1.42), (x + 0.12, 1.36), (x + 0.02, 1.27), (x, 0.95), (x + 0.10, 0.42), (x - 0.12, 0.47)):
                ion(b, p, q)
            b.arrow((x, 0.82), (x, 0.48), color="ink", width=0.8)
        else:
            capsaicin(b, x - 0.33, 1.30, 0.150, deg=160)
            for p, q in ((x + 0.02, 1.42), (x + 0.24, 1.36), (x + 0.10, 1.29), (x + 0.40, 1.44)):
                ion(b, p, q)
        head(b, x, 2.32, name)
        say(b, x, 0.14, "open" if yes else "closed")
    say(b, 1.27, 1.56, "capsaicin")
    lead(b, (1.12, 1.45), (0.86, 1.02))
    lead(b, (1.42, 1.45), (1.58, 1.35))
    say(b, 0.16, 1.40, "ions")
    lead(b, (0.33, 1.40), (0.44, 1.41))
    bodies.mouse(b, at=(0.30, 1.74), long=0.62, level=1)
    hen(b, 1.72, 1.66, 0.52, fruit=False)
    b.caption = "one channel, two animals"

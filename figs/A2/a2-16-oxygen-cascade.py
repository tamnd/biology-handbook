"""A2, Chapter 16, fig:a2-16-oxygen-cascade (section 1). The falling pressures of oxygen from the air to the inside of a muscle fibre, at rest and at the hardest work."""

from _a2_16 import GREY, Plot, say, w
from bhb.figlib import figure

W, H = w(1), 3.2
STOPS = [("outside", "air"), ("moist", r"air\,"), ("alveoli", ""), ("artery", ""), ("vein of", "the leg"), ("inside", "the fibre")]
REST = [160, 150, 100, 95, 40, 34]
WORK = [160, 150, None, 115, 22, 3]


@figure("a2-16-oxygen-cascade", size=(W, H), aspect="equal",
        alt="A plot with six stops from left to right: outside air, moist air, alveoli, artery, vein of the leg, inside the fibre. The upright axis is the pressure of "
            "oxygen from 0 to 160 mmHg. The grey steps for rest have the heights 160, 150, 100, 95, 40 and 34. The red steps for one thigh at its hardest work have "
            "160, 150, no value for the alveoli, 115, 22 and 3.")
def cascade(c):
    c.view(0, W, 0, H)
    q = Plot(c, (0.52, 0.52, W - 0.05, H - 0.36), (0, 6), (0, 172))
    q.frame(yt=(0, 40, 80, 120, 160), yname="pressure of oxygen, mmHg")
    for i, (a, b) in enumerate(STOPS):
        x = q.at(i + 0.5, 0)[0]
        say(c, x, 0.37, a)
        if b:
            say(c, x, 0.21, b)
    for vals, color, d, wide in ((REST, GREY, 0.0, 2.6), (WORK, "accent", 0.0, 2.6)):
        old = None
        for i, v in enumerate(vals):
            if v is None:
                continue
            y = v + (2.2 if color == "accent" and i < 2 else 0)
            a, b = q.at(i + 0.10, y), q.at(i + 0.90, y)
            if old:
                c.segment(old, a, color=color, width=0.8, dash="dashed")
            c.segment(a, b, color=color, width=wide)
            old = b
    lab = {0: (160, None), 1: (150, None), 2: (100, None), 3: (95, 115), 4: (40, 22), 5: (34, 3)}
    for i, (r, k) in lab.items():
        x = q.at(i + 0.5, 0)[0]
        if i < 2:
            say(c, x, q.at(0, r)[1] - 0.14, str(r))
        else:
            say(c, x, q.at(0, r)[1] + (-0.14 if i in (2, 3) else 0.13), str(r))
        if k is not None:
            say(c, x, q.at(0, k)[1] + 0.13, str(k), color="accent")
    x, y = 3.35, H - 0.42
    c.segment((x, y), (x + 0.28, y), color=GREY, width=2.6); say(c, x + 0.33, y, "at rest", pos="right")
    c.segment((x, y - 0.24), (x + 0.28, y - 0.24), color="accent", width=2.6); say(c, x + 0.33, y - 0.24, "one thigh, hardest work", pos="right")

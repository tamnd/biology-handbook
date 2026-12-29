"""A2, Chapter 16, fig:a2-16-summary. The chapter in three pictures: one breath, three days, many bodies."""

from _a2_16 import GREY, SHADE, head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75


@figure("a2-16-summary", size=(W, H), aspect="equal",
        alt="Three panels. One breath: five steps that go down from 160 to 34, for air, alveoli, artery, vein and fibre. Three days: three boxes, run, fever and no food, "
            "each with what the blood carries and how fast: oxygen and heat in minutes, signals in hours, fuel in a day. Many bodies: a cloud of dots over a line, with "
            "a small triangle for the mean.")
def summary(c):
    c.view(0, W, 0, H)
    head(c, 0.85, H - 0.13, "One breath"); head(c, 2.72, H - 0.13, "Three days"); head(c, 4.52, H - 0.13, "Many bodies")
    for x in (1.72, 3.74):
        c.segment((x, 0.10), (x, H - 0.05), color=GREY, width=0.6)
    vals = [("air", 160), ("alveoli", 100), ("artery", 95), ("vein", 40), ("fibre", 34)]
    old = None
    for i, (t, v) in enumerate(vals):
        y = 0.42 + v / 160 * 1.72
        a, b = 0.08 + 0.30 * i, 0.08 + 0.30 * i + 0.27
        if old:
            c.segment(old, (a, y), color="accent", width=0.8, dash="dashed")
        c.segment((a, y), (b, y), color="accent", width=2.6)
        old = (b, y)
        if i == 0:
            say(c, a - 0.02, y + 0.14, "air 160", pos="right")
        elif i == 1:
            say(c, a + 0.12, y - 0.15, "alveoli", pos="left")
        elif i == 2:
            say(c, a, y + 0.14, "artery 95", pos="right")
        elif i == 3:
            say(c, a + 0.10, y - 0.15, "vein 40", pos="left")
        else:
            say(c, b + 0.02, y + 0.15, "34", pos="left")
    say(c, 1.22, 0.42, "fibre")
    c.segment((1.36, 0.55), (1.40, 0.74), width=0.6)
    say(c, 0.85, 0.12, "oxygen, mmHg")
    for i, (t, u, v, fill) in enumerate((("run", "oxygen and heat", "in minutes", SHADE), ("fever", "signals", "in hours", tint("signal", 0.82)), ("no food", "fuel", "in a day", tint("wall", 0.75)))):
        y = 1.95 - 0.72 * i
        c.rounded_rect(1.86, y - 0.29, 3.60, y + 0.31, 0.07, color="ink", width=0.8, fill=fill)
        say(c, 2.73, y + 0.15, r"\textit{" + t + "}")
        say(c, 2.73, y - 0.10, f"{u}, {v}")
    n = [1, 2, 4, 5, 3, 3, 1, 1, 0, 1]
    for i, k in enumerate(n):
        for j in range(k):
            c.circle((3.92 + 0.135 * i, 0.72 + 0.135 * j), 0.058, fill=tint("accent", 0.35), color="ink", width=0.5)
    c.segment((3.84, 0.65), (5.22, 0.65), width=0.8)
    c.polygon([(4.42, 0.64), (4.35, 0.52), (4.49, 0.52)], fill="ink", color=None)
    say(c, 4.42, 0.40, "mean")
    say(c, 4.52, 2.02, "each dot"); say(c, 4.52, 1.84, "is a person")

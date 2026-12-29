"""F6, Chapter 4, fig:f6-04-call-strip (02-what-goes-in-and-what-comes-out.md). Memory during one call, in four pictures."""

import math

from _f6_04 import HOT, box, code, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.25
D = 5.0
S, V = f"{math.pi * D * D:.1f}", f"{math.pi / 6 * D ** 3:.1f}"
assert (S, V) == ("78.5", "65.4")


@figure("f6-04-call-strip", size=(W, H), aspect="equal", panels=4, cols=4,
        alt="Four panels in a row show memory during a call of ballSizes. Each panel has the boxes of main at the top and the boxes of the function below. In panel a, the call, main has no boxes and the function has widthMicro with 5. In "
            "panel b, the work, the function has widthMicro 5, surface 78.5 and volume 65.4. In panel c, the return, two arrows carry 78.5 and 65.4 up into the boxes surface and volume of main. In panel d, after the call, main keeps surface "
            "78.5 and volume 65.4, and the place of the function is empty.")
def strip(a, b, c, d):
    left, right, wide = 0.33, 0.93, 0.50
    for p in (a, b, c, d):
        p.view(0, 1.26, -0.02, 2.80)
        p.rounded_rect(0.02, 1.98, 1.24, 2.78, 0.06, fill=tint("ink", 0.95), color="muted", width=0.8)
        code(p, 0.10, 2.65, "main", pos="right")
        if p is d:
            p.rounded_rect(0.02, 0.0, 1.24, 1.56, 0.06, color="muted", width=0.8, dash="dashed")
            say(p, 0.63, 0.78, "empty")
        else:
            p.rounded_rect(0.02, 0.0, 1.24, 1.56, 0.06, fill=tint("ink", 0.86), color="ink", width=1.0)
            code(p, 0.10, 0.14, "ballSizes", pos="right")
            box(p, 0.63, 0.54, wide, 0.26, "5", "widthMicro", fill=HOT if p is a else "white")
    a.arrow((0.63, 1.90), (0.63, 0.92), color="accent", width=1.6)
    code(a, 0.70, 1.76, "5", pos="right", color="accent")
    for p in (b, c):
        box(p, left, 1.16, wide, 0.26, S, "surface", fill=HOT if p is b else "white")
        box(p, right, 1.16, wide, 0.26, V, "volume", fill=HOT if p is b else "white")
    for p in (c, d):
        box(p, left, 2.18, wide, 0.26, S, "surface", fill=HOT if p is c else "white")
        box(p, right, 2.18, wide, 0.26, V, "volume", fill=HOT if p is c else "white")
    for x in (left, right):
        c.arrow((x, 1.52), (x, 2.02), color="accent", width=1.6)
    a.caption, b.caption, c.caption, d.caption = "the call", "the work", "the return", "after"

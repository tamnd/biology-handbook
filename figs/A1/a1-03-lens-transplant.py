"""A1, Chapter 3, fig:a1-03-lens-transplant (05-loss-is-change.md). One lens of a surface fish in the eye cup of a cavefish.
Simplified, after yamamoto2000 and strickler2007; not to scale."""

from _a1_03 import GREY, PALE, bold, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.45
SKIN = tint("ink", 0.88)


def head(c, x, y, s=1.0):
    """A head from the front."""
    c.spline([(x + s * u, y + s * v) for u, v in ((0.0, 0.40), (0.26, 0.35), (0.42, 0.16), (0.43, -0.08), (0.30, -0.30), (0.0, -0.40), (-0.30, -0.30),
                                                  (-0.43, -0.08), (-0.42, 0.16), (-0.26, 0.35))], closed=True, fill=SKIN, color="ink", width=1.0)
    c.spline(oval(x, y - 0.24 * s, 0.10 * s, 0.022 * s), closed=True, fill=tint("ink", 0.6), color="ink", width=0.7)


def eye(c, x, y, cup, lens=0.05, colour=GREY):
    """An eye cup of the radius `cup` with its lens."""
    c.circle((x, y), cup, fill=tint("ink", 0.62), color="ink", width=0.8)
    if lens:
        c.circle((x, y), lens, fill=colour, color="white", width=0.8)


@figure("a1-03-lens-transplant", size=(W, H), aspect="equal",
        alt="Four numbered panels with heads seen from the front. 1, the head of an embryo of a surface fish and that of a "
            "cavefish, each with two eye cups that hold a lens. 2, an arrow carries one lens from the surface fish into the "
            "left eye cup of the cavefish; the right cup keeps its own lens. 3, some days later, the cup with the new lens "
            "has grown, and the lens in the other cup breaks down. 4, after two months, the cavefish has one large eye with a "
            "pupil on the left side, and skin closes over the small rest on the right side.")
def lens_transplant(c):
    c.view(0, W, 0, H)
    pw, ph = (W - 0.14) / 2, (H - 0.12) / 2
    heads = ["1  two embryos", "2  one lens moves", "3  some days later", "4  after two months"]
    org = [(0.02, H - 0.02 - ph), (0.12 + pw, H - 0.02 - ph), (0.02, 0.02), (0.12 + pw, 0.02)]
    for (x, y), t in zip(org, heads, strict=True):
        c.rounded_rect(x, y, x + pw, y + ph, 0.08, color="muted", width=0.8, fill="white")
        bold(c, x + 0.10, y + ph - 0.15, t, pos="right")
    E, up = 0.27, 0.05
    for k in (0, 1):
        x, y = org[k]
        for m, name in ((0.68, "surface fish"), (1.90, "cavefish")):
            cx, cy = x + m, y + 0.79
            head(c, cx, cy)
            for side in (-1, 1):
                surf = name == "surface fish"
                gone = k == 1 and surf and side == 1
                new = k == 1 and not surf and side == -1
                eye(c, cx + side * E, cy + up, 0.105 if surf else 0.085, 0 if gone else 0.052, colour="accent" if surf or new else PALE)
            say(c, cx, y + 0.20, name)
    x, y = org[1]
    a, b = (x + 0.68 + E, y + 0.79 + up + 0.13), (x + 1.90 - E, y + 0.79 + up + 0.13)
    c.spline([a, ((a[0] + b[0]) / 2, a[1] + 0.20), (b[0] - 0.03, b[1] + 0.05)], color="accent", width=1.8, cap="round")
    c.polygon([(b[0] + 0.01, b[1] - 0.02), (b[0] - 0.12, b[1] + 0.035), (b[0] - 0.035, b[1] + 0.12)], fill="accent", color="accent", width=0.3)
    x, y = org[2]
    cx, cy = x + 0.72, y + 0.70
    head(c, cx, cy, 1.12)
    eye(c, cx - 0.30, cy + up, 0.15, 0.075, colour="accent")
    c.circle((cx + 0.30, cy + up), 0.085, fill=tint("ink", 0.62), color="ink", width=0.8)
    for u, v, r in ((-0.02, 0.02, 0.020), (0.025, 0.015, 0.014), (0.0, -0.025, 0.017), (0.035, -0.02, 0.010)):
        c.circle((cx + 0.30 + u, cy + up + v), r, fill=PALE, color=None)
    say(c, x + 1.30, y + 1.02, ["left: the cup", "has grown"], pos="right")
    say(c, x + 1.30, y + 0.55, ["right: own lens", "breaks down"], pos="right")
    x, y = org[3]
    cx, cy = x + 0.72, y + 0.70
    head(c, cx, cy, 1.18)
    ex = (cx - 0.31, cy + up)
    c.circle(ex, 0.185, fill="white", color="ink", width=1.0)
    c.circle(ex, 0.140, fill=tint("ink", 0.62), color=None)
    c.circle(ex, 0.075, fill="ink", color=None)
    c.circle((ex[0] + 0.03, ex[1] + 0.03), 0.018, fill="white", color=None)
    c.spline(oval(cx + 0.31, cy + up, 0.075, 0.045), closed=True, fill=tint("ink", 0.78), color=None, width=0)
    c.spline([(cx + 0.21, cy + up), (cx + 0.31, cy + up - 0.035), (cx + 0.41, cy + up)], color="ink", width=1.0)
    say(c, x + 1.30, y + 1.02, ["left: large eye", "with a pupil"], pos="right")
    say(c, x + 1.30, y + 0.55, ["right: skin", "closes over it"], pos="right")

"""A1, Chapter 12, fig:a1-12-step (section 2). One step of a tube foot in four pictures; the body moves to the right."""

from _a1_12 import CODE, SKIN, foot, lines, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 2.3
TOP = 0.98


def scene(c, x, tip, bulb, glue=None, arrows=()):
    c.view(-0.62, 0.62, -0.18, 1.72)
    c.polygon([(-0.62, -0.13), (0.62, -0.13), (0.62, 0), (-0.62, 0)], fill=tint("muted", 0.7), color=None)
    c.segment((-0.62, 0), (0.62, 0), color="ink", width=0.8)
    if glue is not None:
        c.polygon(oval(glue, 0.012, 0.15, 0.022), fill="accent", color="accent", width=1.2)
    foot(c, (x, TOP), tip, bulb)
    c.polygon([(-0.62, TOP), (0.62, TOP), (0.62, TOP + 0.11), (-0.62, TOP + 0.11)], fill=SKIN, color=None)
    for y in (TOP, TOP + 0.11):
        c.segment((-0.62, y), (0.62, y), color="ink", width=0.8)
    for p, q in arrows:
        c.arrow(p, q, width=1.2)


@figure("a1-12-step", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four pictures of one tube foot under a band of body wall, with a bladder above the band: the bladder is squeezed and the foot reaches down; the disc holds with a"
            " film of glue; the foot leans while the body moves to the right; the foot is short and free, the bladder is large, and a patch of glue stays on the ground.")
def step(a, b, c, d):
    y = TOP + 0.31
    scene(a, -0.2, (-0.2, 0.05), (0.075, 0.18), arrows=[((-0.52, y), (-0.31, y)), ((0.12, y), (-0.09, y)), ((0.02, 0.62), (0.02, 0.3))])
    a.caption = "reach"
    scene(b, -0.2, (-0.2, 0.02), (0.075, 0.18), glue=-0.2)
    say(b, 0.3, 0.32, "glue")
    b.path([(0.12, 0.27), (-0.06, 0.05)], color="ink", width=0.6)
    b.caption = "hold"
    scene(c, 0.18, (-0.2, 0.02), (0.075, 0.18), glue=-0.2, arrows=[((-0.4, y), (-0.02, y))])
    c.caption = "swing"
    scene(d, 0.18, (0.18, 0.5), (0.17, 0.17), glue=-0.2, arrows=[((0.45, 0.45), (0.45, 0.8))])
    d.caption = "let go"

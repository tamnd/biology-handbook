"""A1, Chapter 14, fig:a1-14-crutch (01-a-fish-that-walks-on-mud.md). One step of a mudskipper in four pictures; the fish moves to the right."""

from _a1_14 import CODE, MUD, mudskipper, w  # noqa: F401
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 2.75
MARK = 1.65


def scene(c, x, words, tip, lift=0.0, air=False):
    c.view(-0.02, 2.5, -0.13, 0.95)
    c.polygon([(-0.02, -0.1), (2.5, -0.1), (2.5, 0), (-0.02, 0)], fill=MUD, color=None)
    c.segment((-0.02, 0), (2.5, 0), color="ink", width=0.8)
    c.polygon([(MARK - 0.07, 0.0), (MARK + 0.07, 0.0), (MARK, -0.075)], fill="ink", color="ink", width=0.4)
    s = 1.5
    mudskipper(c, x, 0.005, s, lift=lift, tip=((tip - x) / s if tip else 0.99, 0.0 if not air else 0.04), air=air, width=0.9)
    c.caption = words


@figure("a1-14-crutch", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four pictures of one mudskipper from the side on level ground, with a small dark mark at the same place in each: the belly on the ground and the front fin set down in front"
            " of the shoulder; the front of the body lifted, with an arrow up; the body moved past the fin, whose tip is still at the mark; the belly down and the fin in the air ahead.")
def crutch(a, b, c, d):
    scene(a, 0.37, "plant", MARK + 0.05)
    scene(b, 0.5, "lift", MARK + 0.02, lift=0.15)
    b.arrow((2.2, 0.4), (2.2, 0.78), width=1.3, color="muted")
    scene(c, 0.8, "swing over", MARK, lift=0.13)
    c.arrow((0.5, 0.62), (1.0, 0.62), width=1.3, color="muted")
    scene(d, 0.8, "reach", None, air=True)

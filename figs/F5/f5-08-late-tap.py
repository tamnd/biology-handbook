"""F5, Chapter 8, fig:f5-08-late-tap (01-a-shower-that-answers-late.md). One rule for the hand, computed with no delay,
with a delay of one step and with a delay of three steps."""

from _f5_08 import CODE, axes, w  # noqa: F401
from bhb.figlib import figure

DELAYS = (0, 1, 3)
NAMES = ("no delay", "one step late", "three steps late")


def run(late, steps=16):
    gap = [-8.0] * (late + 1)
    for _ in range(steps):
        gap.append(gap[-1] - 0.5 * gap[-1 - late])
    return gap[late:]


@figure("f5-08-late-tap", size=(w(1), 2.15), panels=3, cols=3,
        alt="Three graphs of the warmth of water against 16 steps, each from 30 degrees with a dashed line at 38 degrees."
            " Panel a climbs to the line and stays. Panel b passes it once by 2 degrees and settles. Panel c swings above"
            " and below it, to 48 and then to 26 degrees.")
def tap(cs):
    for c, late, name in zip(cs, DELAYS, NAMES):
        c.view(0, 1.68, 0, 1.75)
        f = axes(c, (0, 16), (24, 50), (0.36, 0.42, 1.52, 1.42), [(t, str(t)) for t in (0, 8, 16)],
                 [(t, str(t)) for t in (30, 38, 46)], "step", "warmth, °C")
        c.segment(f(0, 38), f(16, 38), color="muted", width=0.7, dash="dashed")
        pts = [f(k, 38 + g) for k, g in enumerate(run(late))]
        c.path(pts, color="accent", width=1.1)
        for p in pts:
            c.point(p, r=1.1, color="accent")
        c.caption = name

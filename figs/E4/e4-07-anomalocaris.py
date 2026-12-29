"""E4, Chapter 7, fig:e4-07-anomalocaris (05-animals-put-together-wrongly.md). Three finds and one animal, in outline
after the abstract of Whittington and Briggs 1985 and the page of the Royal Ontario Museum on Anomalocaris canadensis."""

import numpy as np

from _e4_07 import CODE, LIVE, anomalocaris_below, claw, curve, head, leaf, paint, ring, say, sh, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55


def flat_body():
    """The long body without its head parts, as it was first seen."""
    out = [p for p in anomalocaris_below()]
    keep = []
    for kind, pts, role in out:
        q = np.asarray(pts, float)
        if q[:, 0].max() < 0.86 or (kind == "poly" and role == "body"):
            keep.append((kind, q, role))
    return keep


@figure("e4-07-anomalocaris", size=(W, H), aspect="equal",
        alt="Panel a, three finds with their first names: a bent row of segments with spines, a ring of plates with a hole, and a flat long body. Panel b, one animal from below, with two bent claws in front, a ring mouth behind them, eyes on stalks, flaps along each side and a tail fan. Lines join the claw and the ring to the same parts.")
def three_in_one(c):
    c.view(0, W, 0, H)
    head(c, 0.04, H - 0.13, "(a) three finds", pos="right")
    head(c, 0.04, 2.08, "(b) one animal, 1985", pos="right")
    say(c, 0.92, 3.16, "a sea cucumber, 1911")
    say(c, 2.78, 3.16, "a jellyfish, 1911")
    say(c, 4.50, 3.16, "a shrimp, 1892")
    paint(c, flat_body(), 0.20, 2.66, 1.45, width=0.7)
    ox, oy, s = 0.62, 1.02, 3.05
    paint(c, ring((0, 0), 0.34, 4), 2.78, 2.68, 1, width=0.8)
    paint(c, claw((0, 0), 1.05, 32), 4.10, 2.60, 1, width=0.8)
    paint(c, anomalocaris_below(), ox, oy, s, width=0.7)
    c.path([(2.80, 2.26), (3.30, oy + 0.25)], color="ink", width=1.0, dash="dashed")
    c.path([(4.50, 2.52), (4.10, oy + 0.46)], color="ink", width=1.0, dash="dashed")
    say(c, 4.72, 0.62, "claws")
    say(c, 3.38, 0.20, "eye")
    say(c, 1.72, 0.12, "flaps")
    say(c, 0.40, 0.40, "tail fan")

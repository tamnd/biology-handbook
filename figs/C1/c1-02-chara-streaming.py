"""C1, Chapter 2, fig:chara-streaming. How a stonewort cell stirs itself: a motor on actin drives a flow that
carries molecules far, faster than diffusion could (goldstein2015). Not to scale."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, LIVING, MEMBRANE, STORE, KEY, FLOW, crooked, flow  # noqa: F401

PANELS = 4          # one panel for each step of the streaming mechanism

W, H = 4.6, 13.0


def cell(c):
    """The long cell: a thick wall, a thin living layer, and a wide central vacuole."""
    c.rounded_rect(-W / 2, -H / 2, W / 2, H / 2, 1.2, color="ink", width=1.0, fill=tint(MEMBRANE, 0.45))
    c.rounded_rect(-W / 2 + 0.5, -H / 2 + 0.5, W / 2 - 0.5, H / 2 - 0.5, 1.0, color=MEMBRANE, width=0.5,
                   fill=tint(LIVING, 0.62))
    c.rounded_rect(-W / 2 + 1.1, -H / 2 + 1.1, W / 2 - 1.1, H / 2 - 1.1, 0.8, color="muted", width=0.5,
                   fill=tint(STORE, 0.86))


@figure("c1-02-chara-streaming", size=(FULL, 3.4), panels=PANELS,
        alt="Four panels of one long cell. 1: a motor with a sac on an actin thread near the wall. 2: the layer "
            "of cytoplasm slides up on the left and down on the right. 3: the store in the middle turns with it. "
            "4: one molecule rides far along the cell and then takes a short crooked path to the wall.")
def chara_streaming(a, b, cc, d):
    for panel in (a, b, cc, d):
        cell(panel)
    # 1: a myosin motor with a sac rides along an actin thread near the wall
    xw = W / 2 - 0.9
    a.path([(xw, -4), (xw, 5)], color=MEMBRANE, width=0.8)        # the actin thread
    a.circle((xw - 0.5, 1.2), 0.7, color="ink", width=0.7, fill=tint(STORE, 0.7))   # the sac
    a.point((xw, 0.2), color="ink", r=1.6)                        # the motor
    flow(a, (xw, -1), (xw, 3), width=1.0)
    a.caption = "motor on actin"
    # 2: the living layer slides up one side and down the other
    flow(b, (-W / 2 + 0.8, -4), (-W / 2 + 0.8, 4), width=1.1)
    flow(b, (W / 2 - 0.8, 4), (W / 2 - 0.8, -4), width=1.1)
    b.caption = "layer slides"
    # 3: the store in the middle turns with the flow
    th = np.linspace(-0.4 * np.pi, 0.75 * np.pi, 24)
    r = 1.2
    cc.path([(r * np.cos(t), r * np.sin(t)) for t in th], color=FLOW, width=1.1, arrow="->")
    cc.caption = "store turns"
    # 4: one molecule rides far, then takes a short crooked path to the wall
    flow(d, (0, -5), (0, 3.6), color=KEY, width=1.1)
    crooked(d, (0, 3.6), (W / 2 - 1.3, 4.6), color=KEY, width=0.9, steps=6, wobble=0.12, seed=4)
    d.caption = "rides, then wanders"
    bio.not_to_scale(a, (0, -H / 2 - 0.8))

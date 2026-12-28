"""C1, Chapter 2, fig:chara-streaming. How a stonewort cell stirs itself: a motor on actin drives a flow that
carries molecules far, faster than diffusion could (goldstein2015). Not to scale."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio

from _c1_02 import CODE, LIVING, MEMBRANE, STORE, KEY, FLOW, crooked, flow  # noqa: F401

PANELS = 4          # one panel for each step of the streaming mechanism

W, H = 6.0, 13.0
WALL, LAYER = 0.4, 1.3         # the wall and the living layer, drawn too thick to be seen


def cell(c):
    """The long cell: a thick wall, a thin living layer, and a wide central vacuole."""
    c.rounded_rect(-W / 2, -H / 2, W / 2, H / 2, 1.2, color="ink", width=1.0, fill=tint(MEMBRANE, 0.45))
    k = WALL
    c.rounded_rect(-W / 2 + k, -H / 2 + k, W / 2 - k, H / 2 - k, 1.0, color=MEMBRANE, width=0.5,
                   fill=tint(LIVING, 0.62))
    k = WALL + LAYER
    c.rounded_rect(-W / 2 + k, -H / 2 + k, W / 2 - k, H / 2 - k, 0.7, color="muted", width=0.5,
                   fill=tint(STORE, 0.86))


@figure("c1-02-chara-streaming", size=(FULL, 3.4), panels=PANELS,
        alt="Four panels of one long cell. 1: a motor with a sac on an actin thread near the wall. 2: the layer "
            "of cytoplasm slides up on the left and down on the right. 3: the store in the middle turns with it. "
            "4: one molecule rides far along the cell and then takes a short crooked path to the wall.")
def chara_streaming(a, b, cc, d):
    mid = W / 2 - WALL - LAYER / 2          # the middle of the living layer, from the axis of the cell
    for panel in (a, b, cc, d):
        panel.view(-W / 2 - 0.1, W / 2 + 0.1, -H / 2 - 1.3, H / 2 + 0.1)
        cell(panel)
    # 1: a myosin motor with a sac rides along an actin thread near the wall
    xa = -W / 2 + WALL + 0.26
    a.path([(xa, -5), (xa, 5)], color=MEMBRANE, width=1.0)        # the actin thread
    a.path([(xa, -1), (xa + 0.55, -1)], color="ink", width=1.0)   # the motor holds the sac
    a.circle((xa + 0.62, -1), 0.36, color="ink", width=0.7, fill=tint(STORE, 0.5))   # the sac
    a.point((xa, -1), color="ink", r=1.8)                         # the motor
    flow(a, (xa + 0.62, -0.3), (xa + 0.62, 2.4), width=1.2)
    a.caption = "motor on actin"
    # 2: the living layer slides up one side and down the other
    flow(b, (-mid, -4), (-mid, 4), width=1.2)
    flow(b, (mid, 4), (mid, -4), width=1.2)
    b.caption = "layer slides"
    # 3: the store in the middle turns with the layer: up at the left, down at the right
    th = np.radians(np.linspace(215, -40, 40))
    cc.path([(0.75 * np.cos(t), 3.0 * np.sin(t)) for t in th], color=FLOW, width=1.2, arrow="->")
    cc.caption = "store turns"
    # 4: one molecule rides far in the layer, then takes a short crooked path to the wall
    d.point((-mid, -5), color=KEY, r=1.8)
    flow(d, (-mid, -5), (-mid, 3.0), color=KEY, width=1.2)
    crooked(d, (-mid, 3.2), (-W / 2 + WALL, 4.6), color=KEY, width=0.9, steps=7, wobble=0.12, seed=4)
    d.caption = "rides, then wanders"
    bio.not_to_scale(a, (0, -H / 2 - 0.2))

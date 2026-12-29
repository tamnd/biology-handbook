"""E4, Chapter 11, fig:e4-11-opening-plate (index.md). A coal swamp of about 310 million years ago, restored, with a person for scale.

Height of the largest trunk: the fossil from Bolton, about 34.5 m (Thomas and Watson 1976). Height of the tree ferns: 10 to 15 m
at Wuda (Wang and co-workers 2012). Habit of the giant club mosses, a pole first and a crown last: Thomas and Cleal (2018).
Branches, leaves, spacing and water are restored."""

import numpy as np

from _e4_11 import BARK, CODE, DARKWATER, MUD, club_moss, curve, horsetail, lead, oval, say, tree_fern, w, young_pole  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import bodies
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
M = 0.088                       # one metre on the page, in inches
G = 0.36                        # the height of the ground


@figure("e4-11-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a swamp forest. Two giant club mosses stand on straight trunks about 35 metres high and fork at the top. Between them stand a young club moss like a pole with a tuft"
            " of long leaves, two tree ferns and a group of tall thin horsetails. A fallen trunk lies in dark water. A person of 1.7 metres stands at the foot of the largest trunk.")
def plate(c):
    c.view(0, W, 0, H)
    x = np.linspace(0, W, 60)
    ground = G + 0.02 * np.sin(2.3 * x) + 0.012 * np.sin(5.1 * x + 1)
    # trees far off, in mist
    for u, t in ((0.72, 1.55), (1.12, 1.9), (1.88, 1.6), (3.5, 1.95), (4.42, 1.65)):
        mist = tint("plastid", 0.86)
        c.polygon([(u - 0.03, G), (u - 0.016, G + t), (u + 0.016, G + t), (u + 0.03, G)], fill=mist, color=None)
        c.polygon(oval(u, G + t, 0.17, 0.09), fill=mist, color=None)
    c.polygon(np.concatenate([np.stack([x, ground], axis=1), [(W, 0), (0, 0)]]), fill=MUD, color=None)
    c.path(np.stack([x, ground], axis=1), color="ink", width=0.8)
    # dark water in front
    pool = curve([(1.95, 0.27), (2.5, 0.34), (3.3, 0.33), (4.0, 0.3), (4.3, 0.2), (3.7, 0.1), (2.8, 0.08), (2.1, 0.13)], closed=True)
    c.polygon(pool, fill=DARKWATER, color="ink", width=0.7)
    for a, b, y in ((2.3, 2.6, 0.17), (3.5, 3.9, 0.17), (3.0, 3.25, 0.12)):
        c.segment((a, y), (b, y), color="white", width=0.8)
    horsetail(c, 0.16, G - 0.01, 0.95)
    horsetail(c, 0.36, G - 0.02, 1.12)
    horsetail(c, 0.56, G, 0.8)
    tree_fern(c, 3.12, G, 10 * M, 0.075, leaf=0.4)
    tree_fern(c, 4.78, G, 14 * M, 0.085, leaf=0.42)
    club_moss(c, 4.0, G, 32 * M, 0.1, share=0.79, lean=0.05)
    club_moss(c, 1.36, G, 34.5 * M, 0.115, share=0.8, lean=-0.03)
    young_pole(c, 2.42, G, 17 * M, 0.075, tuft_long=0.42)
    # the fallen trunk
    log = np.array([(2.2, 0.2), (3.35, 0.255)])
    c.polygon(sh.tube(log, np.array([0.095, 0.075])), fill=BARK, color="ink", width=0.8)
    c.polygon(oval(2.2, 0.2, 0.028, 0.047, turn=3), fill=tint("membrane", 0.7), color="ink", width=0.7)
    for t in np.linspace(0.12, 0.95, 16):
        p = log[0] + t * (log[1] - log[0])
        c.segment(p + (-0.01, 0.014), p + (0.01, -0.014), color="ink", width=0.4)
    bodies.person(c, at=(1.62, G - 0.02), level=1, long=1.7 * M)
    # words
    say(c, 2.42, 3.16, ["giant", "club moss"])
    lead(c, (2.06, 3.08), (1.44, 2.85))
    say(c, 2.42, 2.22, "young tree")
    say(c, 3.14, 1.74, ["tree", "fern"])
    say(c, 0.06, 1.78, ["tall", "horsetail"], pos="right")
    say(c, 1.95, 0.72, "person")
    lead(c, (1.73, 0.68), (1.66, 0.55))
    c.segment((0.2, 0.13), (0.2 + 10 * M, 0.13), color="ink", width=1.6)
    say(c, 0.2 + 10 * M + 0.06, 0.13, "10 m", pos="right")

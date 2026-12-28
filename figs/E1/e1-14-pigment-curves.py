"""E1, Chapter 14, fig:e1-14-pigment-curves (01). The three cone pigments of the human eye.

The tops are the measured values of Dartnall and co-workers (1983). The shape is the usual template for pigments of
this kind (Govardovskii and co-workers, 2000), without its small second hump, so it is only a sketch."""

import math

from _e1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

TOPS = [(419.0, "blue cone", "series1"), (530.8, "green cone", "series3"), (558.4, "red cone", "series2")]


def share(x, top):
    a = 0.8795 + 0.0459 * math.exp(-((top - 300) ** 2) / 11940)
    u = top / x
    return 1 / (math.exp(69.7 * (a - u)) + math.exp(28 * (0.922 - u)) + math.exp(-14.9 * (1.104 - u)) + 0.674)


@figure("e1-14-pigment-curves", size=(w(0.92), 2.5), aspect="auto",
        alt="A graph with the wavelength of light from 400 to 650 nanometres along the bottom and the share of light"
            " taken up on the upright axis. Three hill-shaped curves of equal height. The blue cone has its top at 419"
            " nanometres. The green cone has its top at 531 and the red cone at 558, so these two curves lie close"
            " together and overlap for most of their width.")
def curves(c):
    ph.Frame(c, (400, 650), (0, 1.0)).axes("", "", xticks=[400, 450, 500, 550, 600, 650], yticks=[0, 0.5, 1.0],
                                           grid=False, over=(6, 0.06))
    for top, _name, color in TOPS:
        peak = max(share(400 + 0.1 * k, top) for k in range(2501))
        c.path([(400 + 1.25 * k, share(400 + 1.25 * k, top) / peak) for k in range(201)], color=color, width=1.7)
        c.segment((top, 0), (top, 1.0), color=color, width=0.8, dash="dashed")
    c.text((424, 1.03), "blue cone, 419", pos="above", gap=1, color="series1")
    c.text((527, 1.03), "green cone, 531", pos="above left", gap=1, color="series3")
    c.text((562, 1.03), "red cone, 558", pos="above right", gap=1, color="series2")
    c.text((525, 0), "wavelength of the light (nm)", pos="below", gap=17, color="mutedtext")
    c.text((400, 1.17), "share of light taken up", pos="above right", gap=2, color="mutedtext")

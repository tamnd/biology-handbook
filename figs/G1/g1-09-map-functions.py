"""G1, Chapter 9, fig:map-functions. Recombination fraction against map distance, raw and with the map functions of

Haldane and Kosambi. The raw line r = d holds only for short distances. As distance grows, multiple crossovers make
the recombination fraction climb more and more slowly, and it never passes one half. Haldane's function assumes no
interference; Kosambi's allows interference, so it stays closer to the raw line at first.
"""

from _g1_09 import CODE, haldane, kosambi, w  # noqa: F401
from bhb.figlib import figure


DMAX = 1.0
XSCALE = 7.6
YSCALE = 9.2
X0, Y0 = 1.1, 0.35


def px(d):
    return X0 + d * XSCALE


def py(r):
    return Y0 + r * YSCALE


@figure("g1-09-map-functions", size=(w(1), 3.2), aspect="auto",
        alt="A graph with map distance d in Morgans on the horizontal axis, from 0 to 1, and recombination fraction r"
            " on the vertical axis, from 0 to 0.5. A dashed horizontal line marks the ceiling at r equals 0.5. Three"
            " curves start together at the origin, where all equal d for short distances. The straight dashed line r"
            " equals d rises fastest and reaches the ceiling at d equals 0.5. The Kosambi curve rises next fastest and"
            " bends over, approaching 0.5 from below. The Haldane curve rises most slowly and stays lowest, also"
            " approaching 0.5. Labels read raw r equals d, Kosambi, and Haldane.")
def map_functions(c):
    # axes
    c.segment((px(0), py(0)), (px(DMAX) + 0.3, py(0)), color="ink", width=1.0, arrow="->")
    c.segment((px(0), py(0)), (px(0), py(0.5) + 0.4), color="ink", width=1.0, arrow="->")
    c.text((px(DMAX) + 0.3, py(0)), "map distance d (Morgans)", pos="below", size="footnotesize", color="mutedtext")
    c.text((px(0), py(0.5) + 0.4), "recombination r", pos="above", size="footnotesize", color="mutedtext")
    for d in (0.0, 0.25, 0.5, 0.75, 1.0):
        c.tick((px(d), py(0)), (0, 1))
        c.text((px(d), py(0)), f"{d:g}", pos="below", size="footnotesize", color="mutedtext", math=False)
    for r in (0.1, 0.2, 0.3, 0.4, 0.5):
        c.tick((px(0), py(r)), (1, 0))
        c.text((px(0), py(r)), f"{r:g}", pos="left", size="footnotesize", color="mutedtext", math=False)

    # ceiling at 0.5
    c.segment((px(0), py(0.5)), (px(DMAX), py(0.5)), color="muted", width=0.9, dash="dashed")

    # raw line r = d, only up to the ceiling at d = 0.5
    c.segment((px(0), py(0)), (px(0.5), py(0.5)), color="ink", width=1.0, dash="dashed")
    c.text((px(0.42), py(0.46)), "raw: r = d", pos="above", size="footnotesize", math=False)

    # Kosambi
    ks = [(px(d / 100.0), py(kosambi(d / 100.0))) for d in range(0, 101)]
    c.spline(ks, color="accent", width=1.3)
    c.text((px(0.82), py(kosambi(0.82)) + 0.05), "Kosambi", pos="above", size="footnotesize", color="accent")

    # Haldane
    hs = [(px(d / 100.0), py(haldane(d / 100.0))) for d in range(0, 101)]
    c.spline(hs, color="ink", width=1.3)
    c.text((px(0.85), py(haldane(0.85)) - 0.1), "Haldane", pos="below", size="footnotesize")

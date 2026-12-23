"""F2, Chapter 5, fig:van-der-waals. Left: two atoms whose drifting electrons line up, giving a faint contact. Right:
two surfaces whose shapes match, held by many contacts, beside a shape that fits poorly and makes few."""

import math

from _f2_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def atom(c, at, drift):
    # electron cloud as a circle; the electrons have drifted by `drift` to one side
    c.circle(at, 0.4, color="ink", width=0.8, fill=tint("ink", 0.9))
    c.circle((at[0] + drift, at[1]), 0.22, color=None, fill=tint("ink", 0.55))


@figure("f2-05-van-der-waals", size=(w(0.9), 2.6), aspect="auto",
        alt="On the left, two round electron clouds close together; in each the cloud has drifted to one side, giving"
            " a small plus end and a small minus end, and the two line up plus to minus, joined by a faint dotted"
            " line. On the right, two surfaces whose bumps and hollows match, fitting closely with many short dotted"
            " contacts along the join; a third shape nearby does not match and makes only one contact.")
def van_der_waals(c):
    # left: two atoms, dipoles in step
    a1, a2 = (0.9, 1.4), (2.1, 1.4)
    atom(c, a1, 0.14)
    atom(c, a2, -0.14)
    c.label((a1[0] - 0.4, 1.4), r"\delta^{+}", pos="left", size="footnotesize", math=True, gap=1.0)
    c.label((a1[0] + 0.42, 1.4), r"\delta^{-}", pos="right", size="footnotesize", math=True, gap=1.0)
    c.label((a2[0] - 0.42, 1.4), r"\delta^{+}", pos="left", size="footnotesize", math=True, gap=1.0)
    c.label((a2[0] + 0.4, 1.4), r"\delta^{-}", pos="right", size="footnotesize", math=True, gap=1.0)
    c.segment((a1[0] + 0.42, 1.4), (a2[0] - 0.42, 1.4), color="accent", width=0.9, dash="dotted")
    c.text((1.5, 0.3), "electrons in step", pos="below", size="footnotesize", color="mutedtext")

    # right: a matching pair of surfaces
    xs = [5.2 + 0.1 * k for k in range(22)]
    left_edge = [(x, 1.9 + 0.22 * math.sin((x - 5.2) * 3.0)) for x in xs]
    right_edge = [(x, 1.9 + 0.22 * math.sin((x - 5.2) * 3.0) + 0.3) for x in xs]
    c.spline(left_edge, color="ink", width=1.1)
    c.spline(right_edge, color="ink", width=1.1)
    for k in range(2, 22, 3):
        x = xs[k]
        y0 = 1.9 + 0.22 * math.sin((x - 5.2) * 3.0)
        c.segment((x, y0), (x, y0 + 0.3), color="accent", width=0.8, dash="dotted")
    c.text((6.3, 2.55), "close fit: many contacts", pos="above", size="footnotesize", color="accent")

    # a shape that does not match, below
    bad = [(5.4 + 0.12 * k, 0.5 + 0.18 * math.sin(k * 1.9)) for k in range(18)]
    c.spline(bad, color="muted", width=1.0)
    c.spline([(5.2, 1.05), (7.6, 1.05)], color="ink", width=1.1)
    c.segment((6.4, 1.05), (6.4, 0.78), color="muted", width=0.8, dash="dotted")
    c.text((6.4, 0.35), "poor fit: few contacts", pos="below", size="footnotesize", color="mutedtext")

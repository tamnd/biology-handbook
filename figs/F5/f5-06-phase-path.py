"""F5, Chapter 6, fig:f5-06-phase-path. The state of the flask as a point in the plane of substrate and pairs, with
little enzyme and with much. Computed with small Runge-Kutta steps."""

from _f5_06 import CODE, Plot, run, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Pairs against substrate, 0 to 30. a: a dashed curve bends up to 0.1. The solid path goes straight up from "
       "the lower right to it and then lies on it down to zero. b: much enzyme, the dashed curve reaches 15. The "
       "solid path runs to the upper left, crosses it near substrate 17 and pairs 11, and stays above it.")


def plane(c, e0, top, ticks, t_end, h):
    c.view(0, 2.55, 0, 2.42)
    p = Plot(c, (0.42, 2.38, 0.47, 2.02), (0, 32), (0, top))
    p.frame((0, 10, 20, 30), ticks, "substrate in µmol/L", "pairs in µmol/L")
    path = run(e0, 30.0, 2, 50, 10, t_end, h)
    keep, last = [], None
    for t, s, q, _ in path:
        z = p.at(s, q)
        if last is None or abs(z[0] - last[0]) + abs(z[1] - last[1]) > 0.012:
            keep.append(z)
            last = z
    c.path(keep, color="accent", width=1.7)
    p.draw(lambda s: e0 * s / (30 + s), 0, 32, width=1.0, dash="dashed")
    c.point(p.at(30, 0), r=2.4)
    c.text(p.at(28.8 if e0 < 1 else 26.4, 0.055 * top), "\\strut start", pos="left", gap=0)
    return p, path, keep


def arrow(c, keep, i):
    c.path([keep[i], keep[i + 5]], color="accent", width=1.7, arrow="->")


@figure("f5-06-phase-path", size=(w(1), 2.75), panels=2, alt=ALT)
def phase(a, b):
    p, path, keep = plane(a, 0.2, 0.12, (0, 0.05, 0.1), 200, 1e-3)
    assert all(abs(q - 0.2 * s / (30 + s)) < 0.0004 for t, s, q, _ in path if t > 0.1)
    up = max(i for i, z in enumerate(keep) if z[1] < p.at(0, 0.062)[1] and z[0] > p.at(29, 0)[0])
    arrow(a, keep, up)
    left = min(i for i, z in enumerate(keep) if z[0] < p.at(15, 0)[0])
    arrow(a, keep, left)
    a.text(p.at(29.2, 0.055), "\\strut fast", pos="left", gap=0)
    a.text(p.at(13, 0.078), "\\strut slow", pos="left", gap=0)
    a.caption = "little enzyme"
    p, path, keep = plane(b, 30.0, 16, (0, 5, 10, 15), 3, 1e-4)
    cross = next(s for t, s, q, _ in path if t > 0 and q > 30 * s / (30 + s))
    assert abs(cross - 16.8) < 0.3
    arrow(b, keep, min(i for i, z in enumerate(keep) if z[1] > p.at(0, 6)[1]))
    arrow(b, keep, min(i for i, z in enumerate(keep) if z[0] < p.at(9, 0)[0]))
    b.text(p.at(20.5, 3.8), "\\strut full model", pos="left", gap=0, color="accent")
    b.segment(p.at(20.6, 4.0), p.at(24.6, 5.2), color="muted", width=0.5)
    b.text(p.at(15, 14.6), "\\strut flows balance", pos="left", gap=0)
    b.segment(p.at(15.2, 14.6), p.at(22.5, 13.1), color="muted", width=0.5)
    b.caption = "as much enzyme as substrate"

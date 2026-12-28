"""C1, Chapter 7, fig:lab-setup (07-lab.md). The home DNA extraction in four steps: chop an onion into salty soapy
water in a warm water bath to break the cells; pour the mush through a strainer; layer cold spirit gently on top; lift
the white stringy clump from the boundary with a wooden stick. No flame. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_07 import DNA, SKIN


CODE = "C1"
GLASS, LIQUID, SPIRIT = "muted", tint(SKIN, 0.78), tint("water", 0.82)


def cup(c, at, level, spirit=0.0, turn=0.0, high=0.82):
    """A glass on its foot at `at`, filled to the height `level`, with a layer of spirit of that thickness on top."""
    x, y = at
    a = np.radians(turn)

    def q(u, v):
        return x + u * np.cos(a) - v * np.sin(a), y + u * np.sin(a) + v * np.cos(a)

    def edge(h):                                 # the half width of the glass at the height h
        return 0.21 + 0.09 * h / high
    top = level + spirit
    if spirit:
        c.polygon([q(-edge(level), level), q(edge(level), level), q(edge(top), top), q(-edge(top), top)], fill=SPIRIT,
                  color=None)
    c.polygon([q(-0.21, 0), q(0.21, 0), q(edge(level), level), q(-edge(level), level)], fill=LIQUID, color=None)
    c.segment(q(-edge(level), level), q(edge(level), level), color=GLASS, width=0.6)
    c.polyline([q(-edge(high), high), q(-0.21, 0), q(0.21, 0), q(edge(high), high)], color=GLASS, width=1.4)
    return q


@figure("c1-07-lab-setup", size=(5.05, 2.2), alt="Four steps of a home DNA extraction. A chopped onion in salty soapy water in a warm bath. The mush poured "
            "through a strainer into a second glass. Cold spirit layered gently on top. A wooden stick lifting a white "
            "stringy clump from the boundary between the layers.")
def lab_setup(c):
    inches(c, 5.05, 2.2)
    xs, y = (0.55, 1.78, 3.02, 4.3), 0.62
    # 1: chopped onion in salty soapy water, in a bath of warm water.
    c.polygon([(xs[0] - 0.5, y - 0.06), (xs[0] + 0.5, y - 0.06), (xs[0] + 0.5, y + 0.36), (xs[0] - 0.5, y + 0.36)],
              fill=tint("water", 0.72), color=None)
    c.polyline([(xs[0] - 0.5, y + 0.5), (xs[0] - 0.5, y - 0.06), (xs[0] + 0.5, y - 0.06), (xs[0] + 0.5, y + 0.5)],
               color=GLASS, width=1.4)
    cup(c, (xs[0], y), 0.56)
    rs = np.random.RandomState(4)
    for k in range(12):
        p = (xs[0] - 0.15 + 0.1 * (k % 4) + rs.uniform(-0.02, 0.02), y + 0.1 + 0.15 * (k // 4) + rs.uniform(-0.02, 0.02))
        c.polygon(shape.place([(-0.04, -0.025), (0.04, -0.025), (0.04, 0.025), (-0.04, 0.025)], p, rs.uniform(0, 180)),
                  fill=tint(SKIN, 0.45), color=SKIN, width=0.5)
    # 2: the mush goes through a strainer into a second glass.
    x = xs[1]
    cup(c, (x, y), 0.26)
    t = np.radians(np.linspace(180, 360, 30))
    c.polygon(np.stack([x + 0.24 * np.cos(t), y + 1.08 + 0.2 * np.sin(t)], axis=1), fill=LIQUID, color=GLASS, width=1.0,
              dash="dotted")
    c.segment((x - 0.26, y + 1.08), (x + 0.6, y + 1.08), color=GLASS, width=1.6)
    for k in range(6):
        p = (x - 0.13 + 0.052 * k, y + 0.98 + 0.03 * (k % 2))
        c.polygon(shape.place([(-0.035, -0.02), (0.035, -0.02), (0.035, 0.02), (-0.035, 0.02)], p, 40 * k),
                  fill=tint(SKIN, 0.45), color=SKIN, width=0.5)
    for dy in (0.78, 0.62, 0.46):
        c.circle((x, y + dy), 0.03, fill=tint(SKIN, 0.6), color=SKIN, width=0.5)
    # 3: cold spirit runs down the wall of the tilted glass and stays on top.
    q = cup(c, (xs[2] + 0.12, y), 0.36, 0.22, turn=14)
    c.path([(xs[2] - 0.42, y + 1.12), (xs[2] - 0.3, y + 1.0), q(-0.26, 0.74), q(-0.24, 0.6)], color="water", width=1.8,
           arrow="->")
    c.text((xs[2] - 0.36, y + 1.2), "spirit", pos="right", gap=0, color="water")
    # 4: a wooden stick lifts the white threads from the boundary.
    x = xs[3]
    cup(c, (x, y), 0.34, 0.3)
    c.segment((x + 0.3, y + 1.2), (x - 0.02, y + 0.36), color=SKIN, width=2.4)
    for seed in (3, 8):
        pts = shape.thread(shape.place(shape.blob(0.11, 0.13, rough=0), (x + 0.02, y + 0.46)),
                           np.random.RandomState(seed), 1.3, 0.03, turn=0.7)
        c.polyline(pts, color=DNA, width=1.6)
        c.polyline(pts, color="white", width=0.9)
    for x, k, words in zip(xs, "1234", (r"salt and soap,\\kept warm", "strain", r"cold spirit\\on top", r"lift the\\threads")):
        lines(c, (x, 0.24), words)
        c.text((x - 0.5, 1.98), k, pos="center", color="muted")

"""C1, Chapter 8, fig:opening-cell. One beta cell of the pancreas, cut open, with the export route laid out from the
nucleus to the blood: the rough endoplasmic reticulum studded with ribosomes, the Golgi stack, a field of insulin
granules with a dark core, and the membrane where one granule has fused and empties into a vessel. A long smooth
arrow follows the cargo from the endoplasmic reticulum, through the Golgi, to the edge. A drawing of our own, not to
scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_08 import BLOOD, CYTO, MEMBRANE, cargo_dot, flow_arrow, golgi, grain, lead, nucleus, rough_er


CODE = "C1"


@figure("c1-08-opening-cell", size=(5.3, 3.35),
        alt="A single rounded cell with its nucleus and a pale network beside it. The network leads to a stack of "
            "flat sacs, and from the stack small round grains bud off and gather near the lower edge. There one grain "
            "touches the cell membrane and spills its dark core into a blood vessel that runs below. An arrow follows "
            "one dot of cargo from the network to the vessel.")
def opening_cell(c):
    inches(c, 5.3, 3.35)
    # The vessel below, and the cell above it.
    c.polygon([(0.7, 0.05), (4.5, 0.05), (4.5, 0.36), (0.7, 0.36)], fill=tint(BLOOD, 0.75), color=None)
    for y in (0.05, 0.36):
        c.segment((0.7, y), (4.5, y), color=BLOOD, width=1.0)
    at = np.array([2.6, 1.8])
    cell = shape.place(shape.blob(1.62, 1.3, rough=0.025, rs=shape.rng("opening"), power=2.6), at)
    foot = min(cell, key=lambda p: abs(p[0] - 3.05) + (10 if p[1] > 1.8 else 0))
    c.polygon(cell, fill=CYTO, color=MEMBRANE, width=1.8)
    core = (1.82, 2.12)
    nucleus(c, core, 0.42)
    rough_er(c, core, 0.55, 0.16, 3, -128, -8, wide=0.06)
    stack = (3.05, 1.8)
    golgi(c, stack, 0.72, 0.42, n=5, angle=-65, bow=0.08)
    mouth = foot + [0, 0.0]
    taken = [(core[0], core[1], 1.05), (*stack, 0.52), (3.6, 1.45, 0.17), (3.42, 1.0, 0.17), (mouth[0], mouth[1] + 0.2, 0.42)]
    rs = np.random.RandomState(7)
    spots = [np.array(p) for p in ((3.62, 1.42), (3.42, 1.0))]
    for _ in range(9000):
        p = at + rs.uniform(-1.6, 1.6, 2)
        if shape.inside(shape.offset(cell, -0.16), [p])[0] and all(np.hypot(p[0] - x, p[1] - y) > r for x, y, r in taken) \
                and all(np.hypot(*(p - q)) > 0.23 for q in spots) and p[0] > 1.5 and p[1] < 2.75:
            spots.append(p)
    for p in spots:
        grain(c, p, 0.09)
    # The grain that has joined the membrane, open to the outside.
    r, half = 0.15, 0.09
    top = mouth + [0, 0.17]
    a = np.radians(np.linspace(-90 + 37, 270 - 37, 50))
    bag = np.vstack([[mouth + [half, -0.0]], np.stack([top[0] + r * np.cos(a), top[1] + r * np.sin(a)], axis=1), [mouth + [-half, 0.0]]])
    c.polygon(np.vstack([bag, [mouth + [-half, -0.03], mouth + [half, -0.03]]]), fill="white", color=None)
    c.polyline(bag, color=MEMBRANE, width=1.6)
    for q in ((-0.04, 0.2), (0.05, 0.14), (0.0, 0.05), (-0.05, -0.12), (0.07, -0.2), (-0.12, -0.28), (0.2, -0.3)):
        cargo_dot(c, mouth + q, 0.03)
    # The road of the cargo.
    flow_arrow(c, [(2.05, 1.5), (2.45, 1.62), (2.72, 1.68)])
    flow_arrow(c, [(3.32, 1.7), (3.5, 1.62), (3.56, 1.53)])
    flow_arrow(c, [(3.6, 1.31), (3.54, 1.19), (3.48, 1.1)])
    flow_arrow(c, [(3.36, 0.92), (3.27, 0.85), (mouth[0] + 0.18, mouth[1] + 0.24)])
    for p, q, words in (((0.92, 2.55), (1.52, 2.35), "nucleus"),
                        ((0.92, 1.72), (1.31, 1.45), r"endoplasmic\\reticulum"),
                        ((0.92, 0.95), (1.27, 0.95), r"cell\\membrane")):
        if words.startswith("cell"):
            q = min(cell, key=lambda s: np.hypot(s[0] - 1.2, s[1] - 1.0))
        lead(c, p, q)
        lines(c, p, words, pos="left", align="right", gap=1.5)
    lead(c, (4.38, 2.2), (3.16, 1.98))
    lines(c, (4.38, 2.2), r"Golgi\\apparatus", pos="right", align="left", gap=1.5)
    lead(c, (4.38, 1.35), (3.68, 1.42))
    lines(c, (4.38, 1.35), r"insulin\\grain", pos="right", align="left", gap=1.5)
    lines(c, (4.55, 0.2), r"blood", pos="right", align="left", gap=1.5, color=BLOOD)

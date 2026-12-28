"""L5, Chapter 1, fig:l5-01-opening-plate (index.md). A street tree cut open to its roots, with forty numbered kinds. Our own
drawing and a made-up example; not to one scale. The names stand in the table of section 01-one-tree-by-the-road.md."""

import numpy as np

import _l5_01 as d
from _l5_01 import BROWN, CODE, GREEN, lines, number, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.58
GROUND = 0.98

# number: (draw, dx, dy of the number), the zones in order
SOIL = [
    (2, lambda c: d.grass(c, 0.42, GROUND, 0.3), (0.18, 1.13)),
    (3, lambda c: d.mushroom(c, 1.02, GROUND, 0.3), (0.8, 1.13)),
    (4, lambda c: d.earthworm(c, 0.62, 0.58, 0.56), (0.16, 0.6)),
    (5, lambda c: d.woodlouse(c, 0.95, 0.26, 0.4, 15), (0.6, 0.2)),
    (6, lambda c: d.millipede(c, 1.86, 0.25, 0.46), (1.86, 0.5)),
    (7, lambda c: d.centipede(c, 2.9, 0.25, 0.5), (2.9, 0.5)),
    (8, lambda c: d.grub(c, 4.0, 0.36, 0.44), (3.68, 0.3)),
    (9, lambda c: d.springtail(c, 4.8, 0.44, 0.46), (4.46, 0.52)),
    (10, lambda c: d.snail(c, 4.75, 1.07, 0.38), (4.44, 1.13)),
]
TRUNK = [
    (11, lambda c: d.moss(c, 1.72, 1.02, 0.42), (1.98, 1.13)),
    (12, lambda c: d.crusty(c, 1.8, 1.42, 0.4), (2.05, 1.36)),
    (13, lambda c: d.leafy(c, 1.82, 1.86, 0.36), (2.07, 1.8)),
    (14, lambda c: d.algae(c, 3.6, 1.12, 0.38), (3.36, 1.01)),
    (15, lambda c: d.ant(c, 2.3, 1.13, 0.32, 60), (2.53, 1.06)),
    (16, lambda c: d.gecko(c, 2.62, 1.74, 0.6, 82), (2.36, 1.9)),
    (17, lambda c: d.jumper(c, 2.92, 1.18, 0.38, 35), (3.17, 1.07)),
    (18, lambda c: d.cicada(c, 2.96, 1.77, 0.42), (3.18, 1.87)),
    (19, lambda c: d.moth(c, 2.3, 1.56, 0.32, 100), (2.13, 1.62)),
    (20, lambda c: d.bracket(c, 3.6, 1.72, 0.44), (3.42, 1.96)),
    (21, lambda c: d.bug(c, 3.3, 1.43, 0.34, 70), (3.53, 1.4)),
]
BRANCHES = [
    (22, lambda c: d.fern(c, 0.42, 2.5, 0.36), (0.16, 2.36)),
    (23, lambda c: d.orchid(c, 1.0, 2.43, 0.36), (0.78, 2.62)),
    (24, lambda c: d.mistletoe(c, 1.95, 2.72, 0.36), (2.1, 2.62)),
    (25, lambda c: d.web(c, 2.7, 2.56, 0.52), (2.42, 2.8)),
    (26, lambda c: d.paper_wasp(c, 3.47, 2.78, 0.46), (3.52, 2.44)),
    (27, lambda c: d.sparrow(c, 3.92, 2.3, 0.36), (3.88, 2.64)),
    (28, lambda c: d.bulbul(c, 4.46, 2.4, 0.38), (4.28, 2.66)),
    (29, lambda c: d.squirrel(c, 4.94, 2.47, 0.38, mirror=True), (4.93, 2.86)),
]
LEAVES = [
    (30, lambda c: d.caterpillar(c, 0.62, 3.0, 0.5), (0.27, 3.08)),
    (31, lambda c: d.aphids(c, 1.3, 3.2, 0.42), (0.96, 3.17)),
    (32, lambda c: d.ladybird(c, 1.86, 3.3, 0.3), (1.66, 3.2)),
    (33, lambda c: d.miner(c, 2.3, 3.2, 0.46), (2.32, 3.42)),
    (34, lambda c: d.galls(c, 3.06, 3.35, 0.42), (2.76, 3.36)),
    (35, lambda c: d.scales(c, 3.72, 3.38, 0.42), (3.72, 3.24)),
    (36, lambda c: d.cricket(c, 1.46, 2.9, 0.38, mirror=True), (1.42, 2.68)),
    (37, lambda c: d.mantis(c, 2.94, 2.98, 0.4, mirror=True), (3.14, 3.1)),
    (38, lambda c: (d.flower(c, 3.72, 2.96, 0.46), d.bee(c, 3.74, 3.0, 0.36, 40)), (3.47, 3.02)),
    (39, lambda c: d.spread(c, 4.32, 3.24, 0.38, 20, colour="signal", feather=False), (4.05, 3.2)),
    (40, lambda c: (d.flower(c, 4.86, 3.16, 0.4), d.bee(c, 4.88, 3.18, 0.34, 150, hover=True)), (4.62, 3.06)),
]
ZONES = [SOIL, TRUNK, BRANCHES, LEAVES]
assert [len(z) for z in ZONES] == [9, 11, 8, 11]
assert [k for z in ZONES for k, _, _ in z] == list(range(2, 41))          # with the tree, number 1, forty kinds


@figure("l5-01-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a street tree cut open to its roots, with forty numbered kinds on it. Number 1 is the tree itself. Nine kinds"
            " live in the soil and at the roots, numbers 2 to 10. Eleven sit on the trunk, numbers 11 to 21. Eight are on the branches,"
            " numbers 22 to 29. Eleven are among the leaves and flowers, numbers 30 to 40.")
def plate(c):
    c.view(0, W, 0, H)
    bark, edge = tint(BROWN, 0.72), "ink"
    # the crown
    t = np.linspace(0, 2 * np.pi, 130, endpoint=False)
    r = 1 + 0.025 * np.cos(17 * t)
    x = 2.645 + 2.54 * r * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** 0.62
    y = 2.87 + 0.665 * r * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** 0.62
    c.spline(np.stack([x, y], axis=1), closed=True, fill=tint(GREEN, 0.84), color=tint(GREEN, 0.2), width=0.9)
    # the soil
    c.polygon([(0.02, 0.02), (W - 0.02, 0.02), (W - 0.02, GROUND), (0.02, GROUND)], fill=tint(BROWN, 0.84), color=None)
    # trunk, limbs and roots in one outline
    c.polygon(d.smooth([(1.4, GROUND), (1.52, 1.35), (1.55, 1.95), (1.3, 2.16), (0.7, 2.36), (0.1, 2.47), (0.1, 2.55), (0.8, 2.49), (1.4, 2.36), (1.68, 2.3),
               (1.85, 2.5), (1.9, 2.8), (1.98, 2.8), (2.0, 2.45), (2.15, 2.28), (2.55, 2.2), (3.05, 2.26), (3.2, 2.45), (3.18, 2.75), (3.27, 2.78),
               (3.38, 2.45), (3.55, 2.33), (3.95, 2.35), (4.5, 2.48), (5.14, 2.52), (5.14, 2.45), (4.5, 2.36), (4.0, 2.16), (3.82, 1.95), (3.82, 1.35), (3.92, GROUND),
               (4.35, 0.86), (5.1, 0.82), (5.1, 0.79), (4.3, 0.76), (3.72, 0.72), (3.5, 0.5), (3.47, 0.06), (3.43, 0.06), (3.36, 0.52), (3.1, 0.68), (2.72, 0.62),
               (2.46, 0.46), (2.4, 0.06), (2.36, 0.06), (2.32, 0.48), (2.05, 0.68), (1.7, 0.66), (1.46, 0.45), (1.36, 0.06), (1.32, 0.06), (1.34, 0.48), (1.3, 0.7),
               (0.9, 0.8), (0.1, 0.86), (0.1, 0.89), (0.95, 0.89)]), fill=bark, color=edge, width=0.8)
    c.polygon([(3.2, 2.7), (3.62, 2.8), (3.62, 2.77), (3.22, 2.62)], fill=bark, color=edge, width=0.7)
    for a, b in ((0.02, 1.25), (4.05, W - 0.02)):
        c.segment((a, GROUND), (b, GROUND), color="ink", width=0.9)
    for z in ZONES:
        for _, draw, _ in z:
            draw(c)
    for z in ZONES:
        for k, _, at in z:
            number(c, *at, k)
    number(c, 2.6, 0.84, 1)
    lines(c, 0.05, 1.98, ["branches", "22 to 29"], pos="right", color="ink")
    lines(c, 0.05, 1.55, ["trunk", "11 to 21"], pos="right", color="ink")
    lines(c, 4.05, 1.98, ["leaves, flowers", "30 to 40"], pos="right", color="ink")
    lines(c, 4.05, 1.55, ["soil and roots", "2 to 10"], pos="right", color="ink")

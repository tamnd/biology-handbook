"""C1, Chapter 16, fig:fate-tree. One egg branches to the specialised cells, through the three germ layers. Schematic,
not to scale."""

import numpy as np

from bhb.figlib import figure, tint

import _c1_16 as k

CODE = "C1"


def branch(c, p, q, width):
    c.segment(p, q, color="muted", width=width)


def glyph_nerve(c, at):
    cx, cy = at
    c.circle((cx, cy), 0.28, color=k.MATURE, width=0.9, fill=tint(k.MATURE, 0.86))
    for a in (120, 160, 210):
        c.segment((cx, cy), (cx + 0.5 * np.cos(np.radians(a)), cy + 0.5 * np.sin(np.radians(a))),
                  color=k.MATURE, width=0.6)
    c.segment((cx + 0.26, cy - 0.05), (cx + 1.0, cy - 0.2), color=k.MATURE, width=0.7)


def glyph_muscle(c, at):
    cx, cy = at
    out = k.blob((cx, cy), 0.9, 0.22, 7, wobble=0.03, n=40)
    c.path(out, color=k.MATURE, width=0.9, closed=True, fill=tint(k.MATURE, 0.86))
    for x in np.linspace(cx - 0.7, cx + 0.7, 6):
        c.segment((x, cy - 0.16), (x, cy + 0.16), color=k.MATURE, width=0.4)


def glyph_gut(c, at):
    cx, cy = at
    c.rounded_rect(cx - 0.28, cy - 0.34, cx + 0.28, cy + 0.28, 0.06, color=k.MATURE, width=0.9,
                   fill=tint(k.MATURE, 0.86))
    for x in np.linspace(cx - 0.22, cx + 0.22, 6):
        c.segment((x, cy + 0.28), (x, cy + 0.42), color=k.MATURE, width=0.5)
    c.circle((cx, cy - 0.18), 0.1, color=k.GENE, width=0.0, fill=tint(k.GENE, 0.35))


def glyph_red(c, at):
    cx, cy = at
    c.circle((cx, cy), 0.3, color=k.MATURE, width=0.9, fill=tint(k.MATURE, 0.86))
    c.circle((cx, cy), 0.13, color=k.MATURE, width=0.6)


def glyph_skin(c, at):
    cx, cy = at
    c.polygon([(cx - 0.5, cy - 0.18), (cx - 0.1, cy - 0.28), (cx + 0.45, cy - 0.12), (cx + 0.5, cy + 0.2),
               (cx + 0.05, cy + 0.3), (cx - 0.45, cy + 0.18)], color=k.MATURE, width=0.9,
              fill=tint(k.MATURE, 0.86))
    c.circle((cx, cy), 0.11, color=k.GENE, width=0.0, fill=tint(k.GENE, 0.35))


@figure("c1-16-fate-tree", size=(5.0, 2.9), aspect="auto",
        alt="A tree from one egg on the left. The first splits make a ball of identical plain cells. Three branches "
            "lead to the germ layers ectoderm, mesoderm and endoderm. Each branches to drawn cells on the right: a "
            "nerve cell and a skin cell from ectoderm, a muscle cell and a red blood cell from mesoderm, and a gut "
            "cell from endoderm. Branches thin and cells grow more different from left to right.")
def fate_tree(c):
    k.egg(c, (0, 0), 0.8)
    c.text((0, -1.0), "one egg", pos="below")
    # the ball of plain, identical cells
    ball = [(1.9, 0.5), (2.3, -0.2), (1.8, -0.5), (2.4, 0.4), (2.0, 0.0)]
    for i, p in enumerate(ball):
        branch(c, (0.8, 0), p, 2.0)
        c.circle(p, 0.26, color="ink", width=0.8, fill="#EFEFEA")
    layers = {"ectoderm": (5.0, 2.3), "mesoderm": (5.0, 0.0), "endoderm": (5.0, -2.3)}
    for name, p in layers.items():
        branch(c, (2.6, 0), p, 1.6)
        c.circle(p, 0.3, color=k.COMMIT, width=1.0, fill=tint(k.COMMIT, 0.8))
        c.text((p[0], p[1] + 0.42), name, pos="above", color=k.COMMIT)
    tips = (("ectoderm", (9.0, 3.0), glyph_nerve, "nerve cell"),
            ("ectoderm", (9.0, 1.5), glyph_skin, "skin cell"),
            ("mesoderm", (9.0, 0.5), glyph_muscle, "muscle cell"),
            ("mesoderm", (9.0, -0.9), glyph_red, "red blood cell"),
            ("endoderm", (9.0, -2.5), glyph_gut, "gut cell"))
    for layer, p, glyph, name in tips:
        branch(c, layers[layer], p, 0.8)
        glyph(c, p)
        c.text((p[0] + 1.15, p[1]), name, pos="right")
    c.text((0.0, -2.9), "the real tree has hundreds of tips", pos="below", color="muted")

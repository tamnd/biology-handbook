"""C1, Chapter 16, fig:opening-fan. The opening plate: one fertilised egg, and the fan of very different cells that
grow from it, all carrying the same DNA. The eight cells share one scale, shown by the 20 micrometre bar; the egg is
far larger and is drawn smaller than that scale, as its label says. The egg diameter (120 micrometre) and the red
cell diameter (7.5 micrometre) are from milo2015; the shapes are our own schematic drawings."""

import numpy as np

from bhb.figlib import figure, tint

import _c1_16 as k

CODE = "C1"

EGG_D = 120.0      # micrometre, milo2015
RED_D = 7.5        # micrometre, milo2015
assert EGG_D == 120.0
assert RED_D == 7.5

SCALE = 0.04       # drawing units per micrometre, for the eight cells
M = k.MATURE


def um(d):
    return SCALE * d


def nucleus(c, at, r):
    c.circle(at, r, color=k.GENE, width=0.0, fill=tint(k.GENE, 0.35))


def c_red(c, at):
    r = um(RED_D) / 2
    c.circle(at, r, color=M, width=1.0, fill=tint(M, 0.85))
    c.circle(at, 0.45 * r, color=M, width=0.7)


def c_neutrophil(c, at):
    r = um(12) / 2
    c.path(k.blob(at, r, r, 7, wobble=0.06, n=28), color=M, width=1.0, closed=True, fill=tint(M, 0.85))
    for i in range(3):
        a = np.radians(90 + i * 120)
        nucleus(c, (at[0] + 0.4 * r * np.cos(a), at[1] + 0.4 * r * np.sin(a)), 0.3 * r)


def c_nerve(c, at):
    r = um(20) / 2
    c.path(k.blob(at, r, r, 8, wobble=0.1, n=24), color=M, width=1.0, closed=True, fill=tint(M, 0.85))
    nucleus(c, at, 0.4 * r)
    for a in (120, 60, 160):
        c.segment(at, (at[0] + 0.9 * r * np.cos(np.radians(a)), at[1] + 0.9 * r * np.sin(np.radians(a))),
                  color=M, width=0.7)
    c.segment((at[0], at[1] - r), (at[0], at[1] - 1.25), color=M, width=1.1)   # the axon, continues off frame


def c_muscle(c, at):
    w, half = um(10) / 2, 1.0
    c.rounded_rect(at[0] - w, at[1] - half, at[0] + w, at[1] + half, w, color=M, width=1.0, fill=tint(M, 0.85))
    for dx in (-0.4 * w, 0.0, 0.4 * w):
        c.segment((at[0] + dx, at[1] - half), (at[0] + dx, at[1] + half), color=M, width=0.4)
    for dy in (-0.6, -0.2, 0.2, 0.6):
        nucleus(c, (at[0] + 0.6 * w, at[1] + dy), 0.2 * w)


def c_gut(c, at):
    s = um(20)
    c.rounded_rect(at[0] - s / 2, at[1] - s / 2, at[0] + s / 2, at[1] + s / 2, 0.06, color=M, width=1.0,
                   fill=tint(M, 0.85))
    for x in np.linspace(at[0] - s / 2 + 0.05, at[0] + s / 2 - 0.05, 8):     # brush border on top
        c.segment((x, at[1] + s / 2), (x, at[1] + s / 2 + 0.1), color=M, width=0.5)
    nucleus(c, (at[0], at[1] - s / 3), 0.16 * s)


def c_bone(c, at):
    r = um(14) / 2
    c.path(k.blob(at, r, r, 9, wobble=0.12, n=20), color=M, width=1.0, closed=True, fill=tint(M, 0.85))
    nucleus(c, at, 0.4 * r)
    for a in range(0, 360, 45):                                             # the fine arms (canaliculi)
        c.segment(at, (at[0] + 1.6 * r * np.cos(np.radians(a)), at[1] + 1.6 * r * np.sin(np.radians(a))),
                  color=M, width=0.4)


def c_fat(c, at):
    r = um(40) / 2
    c.circle(at, r, color=M, width=1.0)
    c.circle(at, 0.92 * r, color=None, fill=tint("energy", 0.75))           # the lipid drop
    nucleus(c, (at[0] + 0.78 * r, at[1] - 0.2 * r), 0.14 * r)               # nucleus pushed to the rim


def c_skin(c, at):
    w, h = um(50) / 2, um(50) / 5
    c.polygon([(at[0] - w, at[1]), (at[0] - 0.6 * w, at[1] + h), (at[0] + 0.6 * w, at[1] + h),
               (at[0] + w, at[1]), (at[0] + 0.6 * w, at[1] - h), (at[0] - 0.6 * w, at[1] - h)],
              color=M, width=1.0, fill=tint(M, 0.85))
    nucleus(c, at, 0.3 * h + 0.08)


# x, drawer, name, tier (0 = upper label row, 1 = lower label row, so neighbours do not touch)
CELLS = ((-5.2, c_red, "red blood cell", 0),
         (-4.1, c_neutrophil, "neutrophil", 1),
         (-2.9, c_nerve, "nerve cell", 0),
         (-1.7, c_muscle, "muscle fibre", 1),
         (-0.5, c_gut, "gut cell", 0),
         (0.7, c_bone, "bone cell", 1),
         (2.3, c_fat, "fat cell", 0),
         (4.6, c_skin, "skin cell", 1))


@figure("c1-16-opening-fan", size=(5.2, 3.4),
        alt="A large fertilised egg at the top, labelled 120 micrometre. Arrows fan down from it to eight very "
            "different cells drawn to one shared scale, shown by a 20 micrometre bar: a red blood cell (7.5 "
            "micrometre), a neutrophil with a lobed nucleus, a nerve cell with an axon running off the frame, a long "
            "muscle fibre with several nuclei, a cube-shaped gut cell with a brush border, a bone cell with fine arms, "
            "a fat cell filled by one drop, and a flat skin cell. The caption says every cell here holds the same DNA "
            "as the egg.")
def opening_fan(c):
    egg = (0.0, 3.1)
    k.egg(c, egg, 0.9)
    c.text((egg[0] + 1.0, egg[1]), "egg, 120 µm", pos="right", color="accent")
    c.text((egg[0] - 1.0, egg[1]), "egg larger than this scale", pos="left", color="muted")
    for x, draw, name, tier in CELLS:
        c.arrow((egg[0] + 0.0, egg[1] - 0.95), (x, 1.15), color="muted", width=0.6)
        draw(c, (x, 0.3))
        c.text((x, -1.35 - 0.55 * tier), name, pos="below")
    # the shared scale bar for the eight cells: 20 micrometre
    bx, by = -5.2, -2.6
    c.segment((bx, by), (bx + um(20), by), color=k.INK, width=1.4)
    for e in (bx, bx + um(20)):
        c.segment((e, by - 0.06), (e, by + 0.06), color=k.INK, width=1.0)
    c.text((bx + um(10), by - 0.1), "20 µm", pos="below")
    c.text((0.0, -3.15), "every cell here holds the same DNA as the egg", pos="center", color="accent")

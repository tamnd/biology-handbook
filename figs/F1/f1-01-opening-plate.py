"""F1, Chapter 1, fig:opening-plate. A ladder of twelve living things and molecules, one panel for each factor of
ten, from a water molecule at 0.1 nanometre to a blue whale at 10 metres. Every panel carries a scale bar, drawn the
same length in every panel but labelled with that panel's decade, so the drawn size of each thing against its bar
shows how it compares with the decade. Schematic drawings; the true sizes are in the captions and the alt text. Micro
sizes from Cell Biology by the Numbers [milo2015]; the blue whale from [goldbogen2019].
"""

import math

from _f1_01 import blob, w
from bhb.figlib import bio, figure

BAR = 4.0                      # the scale bar is this many canvas units in every panel
FRAME = (-6.5, 6.5, -7.0, 3.8)  # the window of every panel, so that the bars of a row stand on one line


def water(c):                  # 0.3 nm across: an oxygen atom and two hydrogen atoms, 104.5 degrees apart
    for s in (-1, 1):
        a = math.radians(-90 + s * 52.25)
        p = (6.1 * math.cos(a), 2.0 + 6.1 * math.sin(a))
        c.segment((0, 2.0), p, width=1.0)
        c.circle(p, 1.15, width=1.0, fill="white")
    c.circle((0, 2.0), 1.7, width=1.2, fill="white")


def dna(c):                    # 2 nm wide, one turn in 3.4 nm
    ys = [-3.6 + 0.1 * k for k in range(73)]
    turn = 2 * math.pi / (3.4 * BAR)
    for k in range(6):
        y = -3.4 + 0.34 * BAR * k
        c.segment((4 * math.sin(turn * y), y), (4 * math.sin(turn * y + 0.75 * math.pi), y), color="muted", width=0.7)
    c.path([(4 * math.sin(turn * y), y) for y in ys], width=1.3)
    c.path([(4 * math.sin(turn * y + 0.75 * math.pi), y) for y in ys], width=1.3)


def oval(c, x, y, rx, ry, **kw):
    c.path([(x + rx * math.cos(2 * math.pi * k / 72), y + ry * math.sin(2 * math.pi * k / 72)) for k in range(72)],
           closed=True, **kw)


def ribosome(c):               # 25 nm across: the small subunit on the large one
    oval(c, 0, -0.9, 5.0, 2.7, width=1.2, fill="white")
    oval(c, 0, 2.0, 3.7, 1.5, width=1.2, fill="white")


def virus(c):                  # 100 nm across with its spikes
    for k in range(12):
        a = math.radians(30 * k)
        c.segment((1.4 * math.cos(a), 1.4 * math.sin(a)), (2.0 * math.cos(a), 2.0 * math.sin(a)), width=0.8)
    c.circle((0, 0), 1.45, width=1.2, fill="white")


def rod(c):                    # 2 um long, with a tail beside the length
    pts = [(-2.6 - 0.65 * k, 0.45 * math.sin(k * math.pi / 2)) for k in range(6)]
    c.spline(pts, width=0.8)
    c.rounded_rect(-2.6, -1.6, 5.4, 1.6, 1.6, width=1.2, fill="white")


def animal_cell(c):            # 15 um across, with its nucleus
    c.circle((0, 0), 3.0, width=1.2, fill="white")
    c.circle((0.8, -0.5), 1.1, width=1.0, fill="light")


def hair(c):                   # 0.08 mm wide, a piece cut out of the length
    for x in (-1.6, 1.6):
        c.segment((x, -3.1), (x, 3.2), width=1.2)
    for y in (-3.1, 3.2):
        c.spline([(-1.6, y), (-0.8, y + 0.35), (0.8, y - 0.35), (1.6, y)], color="muted", width=0.7)


def bee(c):                    # 1.2 cm long
    c.spline([(0.1, 0.9), (-1.5, 2.7), (-2.3, 2.3), (-0.6, 0.8)], width=0.8, closed=True, fill="white")
    c.spline([(0.4, 0.9), (0.2, 3.0), (-0.8, 3.0), (-0.1, 0.9)], width=0.8, closed=True, fill="white")
    oval(c, -1.0, 0, 1.4, 0.85, width=1.1, fill="white")
    for x, h in ((-1.6, 0.76), (-1.05, 0.85), (-0.5, 0.79)):
        c.segment((x, -h), (x, h), width=0.9)
    c.circle((0.85, 0.05), 0.75, width=1.1, fill="light")
    c.circle((1.95, -0.05), 0.45, width=1.0, fill="white")


def mouse(c):                  # 9 cm long, with a tail beside the length
    c.spline([(-1.7, -0.7), (-3.6, -1.1), (-5.0, -0.3)], width=0.8)
    c.spline([(1.8, -0.55), (1.0, 0.35), (-0.2, 0.75), (-1.3, 0.5), (-1.8, -0.4), (-1.2, -1.05), (0.6, -1.05)],
             width=1.1, closed=True, fill="white")
    c.circle((0.55, 0.65), 0.4, width=0.9, fill="white")
    c.point((1.1, -0.15), r=0.7)


def cat(c):                    # 0.5 m long, with a tail beside the length
    c.spline([(-0.9, 0.35), (-1.5, 0.7), (-1.5, 1.4)], width=0.9)
    for x in (-0.75, -0.45, 0.2, 0.5):
        c.segment((x, 0.0), (x, -0.85), width=0.9)
    c.rounded_rect(-0.95, -0.15, 0.6, 0.55, 0.3, width=1.0, fill="white")
    c.path([(0.35, 0.45), (0.35, 1.25), (0.6, 1.0), (0.8, 1.0), (1.05, 1.25), (1.05, 0.45)], width=1.0, closed=True,
           fill="white")


def whale(c):                  # 30 m long
    c.spline([(-6.0, 0.0), (-4.0, 1.1), (-0.5, 1.3), (3.0, 0.6), (4.9, 0.25), (6.0, 0.9), (5.7, 0.05), (6.0, -0.7),
              (4.8, -0.1), (2.5, -0.6), (-1.0, -1.2), (-4.4, -0.9)], width=1.2, closed=True, fill="white")
    c.spline([(-2.2, -0.75), (-1.6, -1.9), (-0.7, -2.1), (-1.0, -1.0)], width=0.9, closed=True, fill="white")
    c.path([(-5.9, -0.1), (-4.2, -0.15), (-3.5, 0.15)], width=0.7)
    c.point((-3.2, 0.35), r=0.8)


PANELS = [
    (water, "0.1 nm", "water, 0.3 nm"),
    (dna, "1 nm", "DNA, 2 nm wide"),
    (ribosome, "10 nm", "ribosome, 25 nm"),
    (virus, "100 nm", "a virus, 100 nm"),
    (rod, "1 µm", "E. coli, 2 µm"),
    (animal_cell, "10 µm", "an animal cell, 15 µm"),
    (hair, "0.1 mm", "a hair, 0.08 mm"),
    (lambda c: blob(c, 0, 0, 1.85, 1.6, seed=2.0), "1 mm", "a grain of sand, 1 mm"),
    (bee, "1 cm", "a honey bee, 1.2 cm"),
    (mouse, "10 cm", "a mouse, 9 cm"),
    (cat, "1 m", "a cat, 0.5 m"),
    (whale, "10 m", "a blue whale, 30 m"),
]


@figure("f1-01-opening-plate", size=(w(0.95), 3.6), panels=12, cols=4, aspect="equal",
        alt="Twelve small panels in a grid, a ladder of sizes with one panel for every factor of ten from a tenth of"
            " a nanometre to ten metres. Each panel holds one drawn thing and a scale bar of the same drawn length,"
            " labelled with that panel's unit, so the size of the thing against the bar shows how big it is. The"
            " panels, in order: a water molecule at 0.3 nanometres with a bar of 0.1 nanometre; a strand of DNA 2"
            " nanometres wide with a bar of 1 nanometre; a ribosome of 25 nanometres with a bar of 10 nanometres; a"
            " virus of 100 nanometres with a bar of 100 nanometres; an Escherichia coli rod 2 micrometres long with"
            " a bar of 1 micrometre; an animal cell 15 micrometres across with a bar of 10 micrometres; a human hair"
            " 0.08 millimetre wide with a bar of 0.1 millimetre; a grain of sand 1 millimetre across with a bar of 1"
            " millimetre; a honey bee 1.2 centimetres long with a bar of 1 centimetre; a mouse 9 centimetres long"
            " with a bar of 10 centimetres; a cat 0.5 metre long with a bar of 1 metre; and a blue whale 30 metres"
            " long with a bar of 10 metres. Each step up the ladder is ten times the last.")
def opening_plate(*ps):
    for c, (thing, bar, caption) in zip(ps, PANELS):
        c.view(*FRAME)
        thing(c)
        bio.scale_bar(c, (-BAR / 2, -4.7), BAR, text=bar)
        c.caption = caption

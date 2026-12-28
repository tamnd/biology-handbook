"""C1, Chapter 1, fig:leeuwenhoek-microscope. Our drawing of a Van Leeuwenhoek single-lens microscope, at life size.

One small lens, held close to the eye, with the specimen on a screw behind it. Lengths in millimetres.
"""

from _c1_kit import lines
from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import MAIN, figure, tint

PLATE_H, PLATE_W = 48.0, 28.0          # the brass plate, about 5 cm tall (life size)
LENS = 1.0                             # the bead lens, about 1 mm across (cocquyt2021 studies this instrument)
assert PLATE_H < 50 and abs(LENS - 1.0) < 1e-9


@figure("c1-01-leeuwenhoek-microscope", size=(90 / 25.4 + 0.12, 3.3),
        alt="A brass plate about five centimetres tall, held between finger and thumb. A tiny bead lens, in the accent"
            " colour, sits in a hole near the top. Behind it the specimen is on the point of a screw, turned up close"
            " to the lens. A call-out rings the lens and marks it about one millimetre across. A scale bar of one"
            " centimetre.")
def leeuwenhoek_microscope(c):
    c.view(-31, 59, -31, 24.5)         # 90 mm in a place of 3.6 inches: life size
    lx, ly = 0.0, 15.0                 # the centre of the lens
    # the brass plate
    c.rounded_rect(-PLATE_W / 2, -PLATE_H / 2, PLATE_W / 2, PLATE_H / 2, 2.0, color="ink", width=1.4,
                   fill=tint("muted", 0.9))
    c.circle((lx, ly), LENS / 2, color="accent", width=1.8)          # the bead lens
    # the screws that carry the specimen up to the lens, behind the plate
    c.segment((4.0, -14.0), (4.0, 12.0), color="muted", width=1.0)
    c.segment((4.0, 12.0), (0.9, ly), color="muted", width=1.0)
    c.point((0.9, ly), r=1.3)                                        # the specimen on the point
    for sy in (-10.0, -4.0):                                         # two adjusting screws
        c.circle((8.0, sy), 1.6, color="muted", width=0.8)
        c.segment((4.0, sy), (9.6, sy), color="muted", width=0.8)
    # the tips of a thumb and a finger that hold the plate
    for s in (-1, 1):
        tip = [(s * 31, -24), (s * 22, -21.5), (s * 13, -18), (s * 10.5, -15), (s * 12, -12.2), (s * 16, -12.2),
               (s * 23, -15), (s * 31, -17.5)]
        c.spline(tip, color="muted", width=1.0, fill="white", layer=MAIN)
    # the call-out that rings the lens
    c.circle((lx, ly), 2.4, color="ink", width=0.8)
    c.segment((2.4, ly + 0.5), (17.4, 18.0), color="muted", width=0.6)
    c.circle((20.0, 18.5), 2.6, color="accent", width=1.8)
    lines(c, (24.0, 18.5), "lens, about\\\\1 mm across", pos="right", align="left")
    # the scale bar, one centimetre
    c.segment((-PLATE_W / 2, -PLATE_H / 2 - 3), (-PLATE_W / 2 + 10.0, -PLATE_H / 2 - 3), width=1.6)
    c.text((-PLATE_W / 2 + 5.0, -PLATE_H / 2 - 3), "1 cm", pos="below")

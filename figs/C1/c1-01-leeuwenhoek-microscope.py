"""C1, Chapter 1, fig:leeuwenhoek-microscope. Our drawing of a Van Leeuwenhoek single-lens microscope, at life size.

One small lens, held close to the eye, with the specimen on a screw behind it. Lengths in millimetres.
"""

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

PLATE_H, PLATE_W = 48.0, 28.0          # the brass plate, about 5 cm tall (life size)
LENS = 1.0                             # the bead lens, about 1 mm across (cocquyt2021 studies this instrument)
assert PLATE_H < 50 and abs(LENS - 1.0) < 1e-9


@figure("c1-01-leeuwenhoek-microscope", size=(w(0.7), 3.3),
        alt="A brass plate about five centimetres tall, held between finger and thumb. A tiny bead lens, in the accent"
            " colour, sits in a hole near the top. Behind it the specimen is on the point of a screw, turned up close"
            " to the lens. A call-out rings the lens and marks it about one millimetre across. A scale bar of one"
            " centimetre.")
def leeuwenhoek_microscope(c):
    lx, ly = 0.0, 15.0                 # the centre of the lens
    # the brass plate
    c.rounded_rect(-PLATE_W / 2, -PLATE_H / 2, PLATE_W / 2, PLATE_H / 2, 2.0, color="ink", width=1.4)
    c.region([(-PLATE_W / 2, -PLATE_H / 2), (PLATE_W / 2, -PLATE_H / 2),
              (PLATE_W / 2, PLATE_H / 2), (-PLATE_W / 2, PLATE_H / 2)], color="muted", k=0.9)
    c.circle((lx, ly), LENS / 2, color="accent", width=1.8)          # the bead lens
    # the screws that carry the specimen up to the lens, behind the plate
    c.segment((4.0, -14.0), (4.0, 12.0), color="muted", width=1.0)
    c.segment((4.0, 12.0), (0.6, ly), color="muted", width=1.0)
    c.point((0.9, ly), r=1.6)                                        # the specimen on the point
    for sy in (-10.0, -4.0):                                         # two adjusting screws
        c.circle((8.0, sy), 1.6, color="muted", width=0.8)
        c.segment((6.4, sy), (9.6, sy), color="muted", width=0.6)
        c.segment((4.0, sy), (6.4, sy), color="muted", width=0.8)
    # finger and thumb holding the plate
    c.spline([(-PLATE_W / 2 - 4.5, -20), (-PLATE_W / 2 - 1, -14), (-PLATE_W / 2 + 1, -16)],
             color="muted", width=3.0, cap="round")
    c.spline([(PLATE_W / 2 + 4.5, -22), (PLATE_W / 2 + 1, -15), (PLATE_W / 2 - 1, -17)],
             color="muted", width=3.0, cap="round")
    # the call-out that rings the lens
    c.circle((lx, ly), 2.4, color="ink", width=0.8)
    c.segment((2.4, ly + 1.0), (14.0, 20.0), color="muted", width=0.6)
    c.circle((17.0, 20.0), 2.6, color="accent", width=1.8)
    c.text((20.0, 20.0), "lens, about 1 mm across", pos="right")
    # the scale bar, one centimetre
    c.segment((-PLATE_W / 2, -PLATE_H / 2 - 3.5), (-PLATE_W / 2 + 10.0, -PLATE_H / 2 - 3.5), width=1.6)
    c.text((-PLATE_W / 2 + 5.0, -PLATE_H / 2 - 3.5), "1 cm", pos="below")

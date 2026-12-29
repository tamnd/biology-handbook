"""F11, Chapter 8, fig:opening-plate. A cage, a mouse and a form with three empty lines."""

from _f11_08 import CODE, box, hx, inch, mouse, nest, tunnel, w, words  # noqa: F401
from bhb.figlib import figure, tint


@figure("f11-08-opening-plate", size=(w(1), 3.0), aspect="equal",
        alt="On a table stands a cage with a wire lid. In it sits a mouse, on all four feet and awake, beside a round "
            "nest of paper strips and a short tube. In front of the cage lies one sheet of paper, with a pencil beside it. "
            "The sheet has three lines, each with a number and nothing written on it: 1, without her? 2, with fewer? "
            "3, with less pain?")
def opening_plate(c):
    inch(c)
    c.path([(0, 0.05), (5.29, 0.05), (4.95, 1.9), (0.34, 1.9)], closed=True, color="ink", width=1.0, fill=hx("F3ECDF"))
    box(c, 0, -0.07, 5.29, 0.05, fill=hx("E3D8C6"))
    x0, x1, y0, y1 = 0.62, 4.32, 1.38, 2.72                    # the front wall of the cage
    d, up = 0.3, 0.27
    c.path([(x0 + d, y0 + up), (x1 + d, y0 + up), (x1 + d, y1 + up), (x0 + d, y1 + up)], closed=True, color="muted",
           width=0.8, fill=hx("F6F9FB"))
    c.path([(x0, y0), (x1, y0), (x1 + d, y0 + up), (x0 + d, y0 + up)], closed=True, color="muted", width=0.8,
           fill=hx("EFE3CC"))
    for k in range(34):                                        # shavings on the floor
        a, b = (k * 0.618) % 1, (k * 0.381) % 1
        px, py = x0 + 0.1 + a * (x1 - x0 - 0.2) + b * d, y0 + 0.03 + b * (up - 0.06)
        c.segment((px, py), (px + 0.06, py + (0.02 if k % 2 else -0.02)), color=hx("C9B48C"), width=0.8)
    nest(c, 1.55, y0 + 0.14, 1.45)
    tunnel(c, 3.98, y0 + 0.13, 1.15)
    mouse(c, 2.85, y0 + 0.07, 1.7)
    for a, b in (((x0, y0), (x0 + d, y0 + up)), ((x1, y0), (x1 + d, y0 + up)), ((x0, y1), (x0 + d, y1 + up)),
                 ((x1, y1), (x1 + d, y1 + up))):
        c.segment(a, b, color="ink", width=0.9)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=1.4)
    c.path([(x0, y1), (x1, y1), (x1 + d, y1 + up), (x0 + d, y1 + up)], closed=True, color="ink", width=1.2,
           fill=hx("E9EDF1"))
    for k in range(1, 31):                                     # the wire lid
        px = x0 + (x1 - x0) * k / 31
        c.segment((px, y1), (px + d, y1 + up), color="muted", width=0.7)
    c.segment((x0 + d / 2, y1 + up / 2), (x1 + d / 2, y1 + up / 2), color="ink", width=0.8)
    # the form, in front of the cage
    a = [(2.2, 0.13), (4.2, 0.13), (4.2, 1.3), (2.2, 1.3)]
    c.path([(x + 0.03, y - 0.03) for x, y in a], closed=True, color=hx("D8CDB9"), width=0.5, fill=hx("D8CDB9"))
    c.path(a, closed=True, color="ink", width=1.0, fill="white")
    for k, line in enumerate(("without her?", "with fewer?", "with less pain?")):
        y = 1.17 - 0.36 * k
        words(c, 2.28, y, f"{k + 1}")
        words(c, 2.43, y, line)
        c.segment((2.5, y - 0.2), (4.08, y - 0.2), color="ink", width=0.7)
    c.path([(0.85, 0.45), (1.75, 0.63), (1.73, 0.71), (0.83, 0.53)], closed=True, color="ink", width=0.9,
           fill=hx("E8C35A"))                                  # the pencil
    c.path([(1.75, 0.63), (1.91, 0.71), (1.73, 0.71)], closed=True, color="ink", width=0.9, fill=tint("ink", 0.8))

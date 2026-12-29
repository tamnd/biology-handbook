"""F6, Chapter 2, fig:f6-02-opening-plate. The bird N1A2 on the scale, in the notebook and in the memory. The values are
those of the table of Gorman and others 2014. Not to scale."""

from _f6_02 import CODE, code, head, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.3)


def crate(c, x, y, wide, name, value, high=0.42):
    """An open box, seen from the front and a little from above."""
    d, e = 0.1, 0.13
    c.polygon([(x, y + high), (x + d, y + high + e), (x + wide - d, y + high + e), (x + wide, y + high)],
              fill=tint("ink", 0.72), color="ink", width=0.8)
    c.polygon([(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)], fill="white", color="ink", width=1.1)
    code(c, x + wide / 2, y + high / 2, value, size="large")
    code(c, x + wide / 2, y + high + e + 0.13, name)


@figure("f6-02-opening-plate", size=SIZE, aspect="equal",
        alt="On the left an Adélie penguin hangs in a cloth bag under a spring scale, with its head out of the bag."
            " Beside it lies a field notebook with the lone number 3800. An arrow leads right to four open boxes that"
            " stand for the memory of a machine. Above each box is a name, code, massGrams, flipperMillimetres and"
            " beakMillimetres, and in the boxes stand N1A2, 3800, 186 and 39.5.")
def plate(c):
    sheet(c, *SIZE)
    x = 0.72
    c.segment((x - 0.5, 3.1), (x + 0.5, 3.1), width=2.4)                       # the pole that carries the scale
    c.arc((x, 3.03), 0.06, -90, 270, width=1.0)
    c.rounded_rect(x - 0.09, 2.27, x + 0.09, 2.97, 0.03, fill="white", color="ink", width=1.0)
    for i in range(9):
        c.segment((x - 0.09, 2.36 + 0.065 * i), (x - (0.0 if i % 4 == 0 else 0.04), 2.36 + 0.065 * i), width=0.6)
    c.segment((x - 0.09, 2.6), (x + 0.09, 2.6), color="accent", width=2.0)     # the mark that moves
    c.segment((x, 2.27), (x, 2.15), width=1.0)
    for s in (-1, 1):                                                          # the cords of the bag
        c.path([(x, 2.15), (x + s * 0.33, 1.55)], width=0.8)
    bag = [(-0.33, 1.55), (-0.2, 1.47), (0.0, 1.44), (0.2, 1.47), (0.33, 1.55), (0.4, 1.3), (0.5, 0.95), (0.48, 0.55),
           (0.3, 0.3), (0.0, 0.24), (-0.3, 0.3), (-0.48, 0.55), (-0.5, 0.95), (-0.4, 1.3)]
    head(c, x + 0.0, 1.36, 1.22)
    c.spline([(x + u, v) for u, v in bag], closed=True, fill=tint("ink", 0.88), color="ink", width=1.2)
    for a in ([(-0.24, 1.42), (-0.3, 1.1), (-0.31, 0.8)], [(0.05, 1.38), (0.06, 1.1), (0.02, 0.85)],
              [(0.26, 1.42), (0.34, 1.1), (0.33, 0.7)], [(-0.12, 0.6), (0.05, 0.5), (0.2, 0.56)]):
        c.spline([(x + u, v) for u, v in a], color="muted", width=0.7)
    nx, ny = 1.42, 0.42                                                        # the notebook
    c.polygon([(nx, ny), (nx + 0.8, ny), (nx + 0.8, ny + 1.0), (nx, ny + 1.0)], fill="white", color="ink", width=1.1)
    for i in range(3):
        c.segment((nx + 0.08, ny + 0.17 + 0.27 * i), (nx + 0.72, ny + 0.17 + 0.27 * i), color="light", width=0.6)
    for i in range(7):
        c.segment((nx + 0.1 + 0.1 * i, ny + 0.93), (nx + 0.1 + 0.1 * i, ny + 1.07), width=1.0)
    c.text((nx + 0.4, ny + 0.575), "\\textit{3800}", size="large")
    c.segment((nx + 0.72, ny + 0.12), (nx + 1.02, ny + 0.4), color="ink", width=2.4)
    c.arrow((nx + 0.4, 1.68), (2.54, 2.1), color="accent", width=1.6)
    c.rounded_rect(2.62, 0.42, 5.14, 3.0, 0.1, fill=tint("ink", 0.95), color="muted", width=0.8)
    words(c, 3.88, 2.82, "the memory of the machine")
    crate(c, 2.86, 1.72, 0.9, "code", "N1A2")
    crate(c, 4.12, 1.72, 0.9, "massGrams", "3800")
    crate(c, 2.86, 0.62, 0.9, "flipperMillimetres", "186")
    crate(c, 4.12, 0.62, 0.9, "beakMillimetres", "39.5")

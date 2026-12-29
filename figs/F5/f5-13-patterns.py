"""F5, Chapter 13, fig:f5-13-patterns (06-spots-from-two-substances.md). Three runs of the rules of the section on a skin
of 60 by 60 cells: no pattern, winding stripes, spots."""

from _f5_13 import ACTIVATOR, CODE, skin, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.5
SIDE = 1.62
CELLS = 60
RUNS = [("(a)~5 times faster", 5, 0.0), ("(b)~20 times faster", 20, 0.0), ("(c)~as (b), one term more", 20, 1.0)]
SHADES = [(-0.25, 0.8), (0.0, 0.55), (0.25, 0.25), (0.5, 0.0)]      # from this level on, this much white


def shade(v):
    out = None
    for level, white in SHADES:
        if v > level:
            out = white
    return out


@figure("f5-13-patterns", size=(W, H), aspect="equal",
        alt="Three square maps of the activator, dark where there is more. Panel a, inhibitor 5 times faster: no pattern."
            " Panel b, 20 times faster: winding stripes about ten cells apart. Panel c, the same with one more term: dark spots,"
            " most of them round, at about even distances.")
def patterns(c):
    c.view(0, W, 0, H)
    a = SIDE / CELLS
    y0 = 0.45
    for k, (name, ratio, more) in enumerate(RUNS):
        x0 = 0.04 + 1.795 * k
        c.text((x0 + SIDE / 2, 2.32), name)
        u = skin(ratio, more, seed=2)
        if abs(u).max() < 0.01:
            c.path([(x0, y0), (x0 + SIDE, y0), (x0 + SIDE, y0 + SIDE), (x0, y0 + SIDE)], closed=True, color=None, fill=tint(ACTIVATOR, 0.8))
        else:
            for j in range(CELLS):
                row = [shade(v) for v in u[j]]
                start = 0
                for i in range(1, CELLS + 1):
                    if i == CELLS or row[i] != row[start]:
                        if row[start] is not None:
                            c.path([(x0 + start * a, y0 + j * a), (x0 + i * a, y0 + j * a), (x0 + i * a, y0 + min(j + 1.2, CELLS) * a),
                                    (x0 + start * a, y0 + min(j + 1.2, CELLS) * a)], closed=True, color=None,
                                   fill=tint(ACTIVATOR, row[start]) if row[start] else ACTIVATOR)
                        start = i
        c.path([(x0, y0), (x0 + SIDE, y0), (x0 + SIDE, y0 + SIDE), (x0, y0 + SIDE)], closed=True, color="ink", width=0.8)
    c.segment((0.04, 0.3), (0.04 + 10 * a, 0.3), color="ink", width=1.4)
    c.text((0.04 + 10 * a + 0.06, 0.3), "10 cells", pos="right")
    c.text((W - 0.04, 0.3), "dark: more activator", pos="left")

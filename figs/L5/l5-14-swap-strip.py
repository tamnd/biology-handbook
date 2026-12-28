"""L5, Chapter 14, fig:l5-14-swap-strip (05-swap-the-labels.md). The swap test in four steps, with the first three pairs."""

import itertools

from _l5_14 import CODE, DIFF, GREEN, WOOD, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4
THREE = DIFF[:3]
ALL = [sum(s * d for s, d in zip(signs, THREE)) / 3 for signs in itertools.product((1, -1), repeat=3)]
assert THREE == [3.5, 2.5, 5] and sum(abs(m) >= sum(THREE) / 3 - 1e-9 for m in ALL) == 2
PW, PH, MID, UNIT = 1.24, 1.2, 0.46, 0.1


def bars(p, values, turned=None):
    p.view(0, PW, 0, PH)
    p.segment((0.08, MID), (PW - 0.08, MID), color="ink", width=0.9)
    for k, v in enumerate(values):
        x = 0.27 + 0.35 * k
        hot = k == turned
        p.polygon([(x - 0.11, MID), (x + 0.11, MID), (x + 0.11, MID + UNIT * v), (x - 0.11, MID + UNIT * v)],
                  fill="accent" if hot else tint("ink", 0.6), color="ink", width=0.7)
        p.text((x, MID + UNIT * v + (0.11 if v > 0 else -0.11)), f"\\strut ${v:g}$", color="accent" if hot else "ink")


def means(p, hot):
    p.view(0, PW, 0, PH)
    s = 0.135
    p.segment((0.03, MID), (PW - 0.03, MID), color="ink", width=0.9)
    for v in (-4, 0, 4):
        x = PW / 2 + s * v
        p.segment((x, MID), (x, MID - 0.05), color="ink", width=0.8)
        p.text((x, MID - 0.17), f"\\strut ${v}$")
    for m in ALL:
        end = hot and abs(m) > 3
        p.circle((PW / 2 + s * m, MID + 0.09), 0.055 if end else 0.045, color=None, fill="accent" if end else "ink", n=20)


@figure("l5-14-swap-strip", size=(w(1), 1.55), panels=4, aspect="equal",
        alt="Four panels, with three pairs. Panel a: three bars point up from a zero line, with 3.5, 2.5 and 5. Panel b: the"
            " middle bar has turned and points down, minus 2.5. Panel c: eight dots on a line of means from minus 4 to 4."
            " Panel d: the same dots, and the two at the ends are filled in colour.")
def swap_strip(a, b, c, d):
    bars(a, THREE)
    a.caption = "the real three"
    bars(b, [THREE[0], -THREE[1], THREE[2]], turned=1)
    b.caption = "swap one"
    means(c, False)
    c.caption = "all eight"
    means(d, True)
    d.caption = "the two ends"

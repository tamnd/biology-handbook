"""F5, Chapter 1, fig:f5-01-queue (07-your-own-model.md). A line at a bakery as a sketch, as a table and as a rule."""

from _f5_01 import CODE, box, flow, lines, push, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.45


def run(n, line=10):
    out = [line]
    for _ in range(n):
        line = line + 6 - 4 if line < 15 else line - 4
        out.append(line)
    return out


@figure("f5-01-queue", size=(W, H), aspect="equal",
        alt="A line at a bakery. Panel a, the sketch: a box named line with a solid arrow in, named come, a solid"
            " arrow out, named served, and a dashed arrow with a minus sign from the box back to the arrow in. Panel b,"
            " the table: steps 0 to 6 with 10, 12, 14, 16, 12, 14, 16 people. Panel c, the rule: below 15, next line is"
            " line plus 6 minus 4; from 15 on, next line is line minus 4.")
def queue(c):
    c.view(0, W, 0, H)
    # (a) the sketch
    c.text((0.02, 2.32), "(a)~the sketch", pos="right")
    y = 1.3
    box(c, 1.0, y, "line", wide=0.56, high=0.4)
    flow(c, (0.1, y), (0.7, y))
    flow(c, (1.3, y), (1.9, y))
    c.text((0.36, y - 0.19), "\\strut come")
    c.text((1.62, y - 0.19), "\\strut served")
    push(c, (1.0, y + 0.22), (0.78, y + 0.52), (0.4, y + 0.06), sign="-", at=(0.75, y + 0.52))
    for k in range(10):
        c.circle((0.15 + 0.135 * k, 0.52), 0.045, color="ink", width=0.8, fill="white", n=16)
        c.path([(0.105 + 0.135 * k, 0.33), (0.105 + 0.135 * k, 0.42), (0.195 + 0.135 * k, 0.42), (0.195 + 0.135 * k, 0.33)], color="ink", width=0.8)
    c.polygon([(1.55, 0.3), (1.9, 0.3), (1.9, 0.62), (1.55, 0.62)], fill="light", color="ink", width=0.8)
    c.spline([(1.6, 0.67), (1.72, 0.76), (1.85, 0.67)], closed=True, fill="signal", color="ink", width=0.7)
    # (b) the table
    c.text((2.2, 2.32), "(b)~the table", pos="right")
    c.text((2.5, 2.05), "\\strut step")
    c.text((3.0, 2.05), "\\strut people")
    c.segment((2.3, 1.93), (3.25, 1.93), color="ink", width=0.8)
    people = run(6)
    assert people == [10, 12, 14, 16, 12, 14, 16]
    for k, v in enumerate(people):
        c.text((2.5, 1.8 - 0.21 * k), f"{k}")
        c.text((3.0, 1.8 - 0.21 * k), f"{v}")
    # (c) the rule
    c.text((3.55, 2.32), "(c)~the rule", pos="right")
    lines(c, 3.62, 1.95, ["If fewer than 15 stand", "in line, then", "next line $=$ line $+$ 6 $-$ 4."], pos="right")
    lines(c, 3.62, 1.2, ["If 15 or more stand", "in line, then", "next line $=$ line $-$ 4."], pos="right")

"""G2, Chapter 2, fig:g2-02-ratios. The ratios of the bases in DNA from eleven sources, as Chargaff printed them in 1951."""

import math

from _g2_02 import FAINT, frame, inch, lead, rows, say, w
from bhb.figlib import figure

W, H = w(1), 2.35


@figure("g2-02-ratios", size=(W, H), aspect="equal",
        alt=("A dot plot with three rows of eleven dots on a scale from 0.4 to 2. In the row A to T all dots lie between 0.95 and 1.12, and "
        "in the row G to C between 0.86 and 1.20. In the row A to G they are spread from 0.4, marked avian tubercle bacillus, to 1.74. "
        "A vertical line stands at 1."))
def ratios(c):
    inch(c, W, H)
    x0, y0, wide, high = 0.80, 0.52, 4.25, 1.66
    c.path([(x0, y0 + high / 3), (x0 + wide, y0 + high / 3), (x0 + wide, y0 + high), (x0, y0 + high)], closed=True, fill=FAINT, color=FAINT, width=0.2)
    at = frame(c, x0, y0, wide, high, (0.36, 2.0), (0, 3), (0.4, 0.5, 0.7, 1, 1.4, 2), (), "ratio", fx=math.log10)
    c.path([at(1, 0), at(1, 3)], color="ink", width=1.0, dash="dashed")
    data = rows("chargaff-ratios", "ratios.csv")
    assert len(data) == 11
    for k, (name, key, color) in enumerate((("A to T", "a_to_t", "series1"), ("G to C", "g_to_c", "series3"), ("A to G", "a_to_g", "ink"))):
        y = 2.5 - k
        say(c, x0 - 0.10, at(1, y)[1], name, "left")
        last = {}
        for r in sorted(data, key=lambda r: float(r[key])):
            p = at(float(r[key]), y)
            n = next(i for i in range(6) if p[0] - last.get(i, -9) > 0.088)
            last[n] = p[0]
            c.circle((p[0], p[1] + (0, 0.095, -0.095, 0.19, -0.19, 0.285)[n]), 0.042, fill=color, color="white", width=0.4)
    say(c, at(0.4, 0.5)[0] - 0.06, at(1, 0.84)[1], "avian tubercle bacillus", "right")
    say(c, at(1.56, 0)[0], at(1, 0.20)[1], "human")

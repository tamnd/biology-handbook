"""A2, Chapter 10, fig:a2-10-stairs (section 7). Heart rate, stroke and oxygen at rest and at full effort: 24 men on a bicycle."""

from _a2_10 import BRIGHT, DARK, PALE, say, w
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

W, H = w(1), 2.75
REST, FULL = (73, 41), (167, 58)


@figure("a2-10-stairs", size=(W, H), panels=2, cols=2, ratios=(1.75, 1), aspect="equal",
        alt="Panel a: two rectangles from the same corner. Across is the heart rate in beats a minute, up is the stroke volume in millilitres for each square metre of body "
            "surface. The small rectangle for rest is 73 wide and 41 high, with the area 3.0 litres a minute. The large one for full effort is 167 wide and 58 high, with "
            "the area 9.7. Panel b: two bars for one litre of arterial blood. At rest 58 millilitres of oxygen are left behind, and at full effort 141.")
def stairs(a, b):
    a.view(0, 3.24, 0, 2.42)
    f = ph.Frame(a, (0, 180), (0, 70), box=(0.44, 0.44, 3.16, 2.12))
    for (r, s), fill in ((FULL, tint("series2", 0.72)), (REST, tint("series1", 0.62))):
        a.polygon([f(0, 0), f(r, 0), f(r, s), f(0, s)], fill=fill, color="ink", width=1.0)
    f.axes("", "", xticks=[0, 73, 167], yticks=[0, 41, 58], grid=False, over=0.08)
    say(a, 0.10, 2.32, "stroke in mL for each m²", pos="right")
    say(a, 1.80, 0.10, "beats a minute")
    p = f(36.5, 22)
    say(a, *p, "rest: 3.0")
    p = f(120, 22)
    say(a, *p, "full effort: 9.7")
    a.caption = "output: rate times stroke"
    b.view(0, 1.85, 0, 2.42)
    y0, k = 0.44, 1.68 / 200
    for x, left, name in ((0.24, 58, "rest"), (1.08, 141, "full effort")):
        b.polygon([(x, y0), (x + 0.56, y0), (x + 0.56, y0 + 200 * k), (x, y0 + 200 * k)], fill=PALE, color=None)
        b.polygon([(x, y0), (x + 0.56, y0), (x + 0.56, y0 + left * k), (x, y0 + left * k)], fill=BRIGHT if left < 100 else DARK, color="ink", width=1.0)
        say(b, x + 0.28, y0 + left * k + 0.12, str(left))
        say(b, x + 0.28, 0.28, name)
    b.segment((0.10, y0), (1.78, y0), color="ink", width=0.9)
    say(b, 0.94, 2.32, "mL of oxygen left")
    b.caption = "from one litre"

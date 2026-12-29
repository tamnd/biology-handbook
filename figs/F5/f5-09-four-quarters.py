"""F5, Chapter 9, fig:f5-09-four-quarters (section 2). The four quarters of a turn, each with what hares and lynx do."""

from _f5_09 import CODE, HUNTER, PREY, hare, lynx, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.tikz import FILL

SIZE = (w(1), 2.35)
PANELS = 4           # one panel for each step of mech:f5-09-four-quarters
# the quarter (level, upright), and whether hares and lynx rise
STEPS = [((1, 0), True, True), ((1, 1), False, True), ((0, 1), False, False), ((0, 0), True, False)]


@figure("f5-09-four-quarters", size=SIZE,
        alt="Four panels. Lower right quarter: hares and lynx rise. Upper right: hares fall, lynx rise. Upper left: both"
            " fall. Lower left: hares rise, lynx fall.")
def quarters(c):
    sheet(c, *SIZE)
    side, gap = 0.98, 1.31
    for k, ((i, j), up, high) in enumerate(STEPS):
        x0, y0 = 0.16 + gap * k, 0.98
        h = side / 2
        c.polygon([(x0 + h * i, y0 + h * j), (x0 + h * (i + 1), y0 + h * j), (x0 + h * (i + 1), y0 + h * (j + 1)),
                   (x0 + h * i, y0 + h * (j + 1))], fill=tint("ink", 0.88), color=None, layer=FILL)
        c.segment((x0, y0), (x0 + side + 0.06, y0), width=0.6, arrow="->")
        c.segment((x0, y0), (x0, y0 + side + 0.06), width=0.6, arrow="->")
        c.segment((x0 + h, y0), (x0 + h, y0 + side), color="muted", width=0.7, dash="dashed")
        c.segment((x0, y0 + h), (x0 + side, y0 + h), color="muted", width=0.7, dash="dashed")
        cx, cy, d = x0 + h * (i + 0.5), y0 + h * (j + 0.5), 0.15
        sx, sy = (1 if up else -1), (1 if high else -1)
        c.segment((cx - d * sx, cy - d * sy), (cx + d * sx, cy + d * sy), width=1.6, arrow="->")
        words(c, x0 + 0.02, y0 + side + 0.17, str(k + 1))
        words(c, x0 + h, y0 - 0.13, "hares")
        if k == 0:
            words(c, x0 + 0.1, y0 + side + 0.17, "lynx", pos="right")
        lynx(c, x0 + 0.3, 0.42, 0.44, width=0.5, spots=False)
        hare(c, x0 + 0.3, 0.06, 0.4, width=0.5)
        for y, grow, color in ((0.44, high, HUNTER), (0.08, up, PREY)):
            a, b = (y, y + 0.27) if grow else (y + 0.27, y)
            c.segment((x0 + 0.78, a), (x0 + 0.78, b), color=color, width=1.8, arrow="->")

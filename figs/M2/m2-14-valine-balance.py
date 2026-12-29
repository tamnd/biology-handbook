"""M2, Chapter 14, fig:m2-14-valine-balance. The nitrogen balance of W. J. Haines on each of 28 days (Rose 1950)."""

from _m2_14 import GREY, inch, lines
from bhb.figlib import BACK, figure, tint

DAYS = [0.31, 0.50, 0.13, 0.33, 0.30, 0.28, 0.51, 0.11, 0.40, -1.26, -1.38, -2.19, -1.27, -0.40, 0.90, 1.45, 1.11, 0.57,
        0.96, -0.09, -0.27, -1.11, -0.30, -0.51, 0.13, 0.79, 1.37, 1.38]
OUT = [(9, 12, "no valine"), (19, 24, "no methionine")]
SX, SY = 0.17, 0.62


@figure(
    "m2-14-valine-balance",
    size=(5.3, 3.0),
    alt=(
        "Twenty-eight bars, one for each day, for nitrogen eaten minus nitrogen lost, in grams. Days 1 to 8, the full mixture:"
        " 0.1 to 0.5 above zero. Days 9 to 12 without valine: above zero on the first day, then below, to minus 2.2 on day 12."
        " Days 13 to 18, full again: back above zero from day 15, up to 1.45. Days 19 to 24 without methionine: below zero from"
        " day 20, to minus 1.1. Days 25 to 28, full again: above zero, up to 1.4."
    ))
def balance(c):
    inch(c)
    for a, b, words in OUT:
        x0, x1 = SX * (a - 0.5), SX * (b + 0.5)
        c.polygon([(x0, -2.35 * SY), (x1, -2.35 * SY), (x1, 1.62 * SY), (x0, 1.62 * SY)], fill=tint("accent", 0.9), color=None, layer=BACK)
        c.text(((x0 + x1) / 2, 1.62 * SY + 0.13), words, color="accent")
    for k, v in enumerate(DAYS, 1):
        on = any(a <= k <= b for a, b, _ in OUT)
        x, h = SX * k, 0.36 * SX
        c.polygon([(x - h, 0), (x + h, 0), (x + h, SY * v), (x - h, SY * v)], fill="accent" if on else GREY,
                  color="accent" if on else "muted", width=0.6)
    c.segment((SX * 0.3, 0), (SX * 28.7, 0), width=1.1)
    c.segment((SX * 0.3, -2.35 * SY), (SX * 0.3, 1.62 * SY), color="muted", width=1.0)
    for v in (-2, -1, 0, 1):
        c.segment((SX * 0.3 - 0.04, SY * v), (SX * 0.3, SY * v), color="muted", width=0.8)
        c.label((SX * 0.3 - 0.05, SY * v), f"{{-}}{-v}" if v < 0 else str(v), pos="left")
    for k in (1, 8, 12, 18, 24, 28):
        c.label((SX * k, -2.35 * SY - 0.04), str(k), pos="below")
    lines(c, (SX * 4.4, 1.35 * SY), "full mixture")
    c.text((SX * 14.5, -2.35 * SY - 0.36), "day")
    c.text((SX * 0.3, 1.62 * SY + 0.13), "g of nitrogen", pos="center")

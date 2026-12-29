"""M2, Chapter 7, fig:m2-07-wing-bands. The four bands of the cytochromes, without air and with air."""

import numpy as np
from _m2_07 import Plot, bend, inch, lines
from bhb.figlib import figure

BANDS = [(604, 6.5, "a"), (564, 4.5, "b"), (550, 4.5, "c"), (521, 10.0, "")]  # middle and half width in nm (Keilin 1925)
HUES = [(500, (0.62, 0.86, 0.74)), (530, (0.68, 0.90, 0.60)), (560, (0.86, 0.93, 0.55)), (585, (0.98, 0.90, 0.55)), (605, (0.99, 0.78, 0.52)), (640, (0.97, 0.62, 0.55))]
NM = (500, 640)


def hue(x):
    xs = [h[0] for h in HUES]
    return "#" + "".join(f"{int(round(255 * np.interp(x, xs, [h[1][k] for h in HUES]))):02X}" for k in range(3))


def strip(c, y, h, dark):
    p = Plot(c, (0.0, 0, 3.72, 1), NM, (0, 1))
    n = 70
    for k in range(n):
        x0, x1 = (NM[0] + (NM[1] - NM[0]) * (k + d) / n for d in (0, 1.06))
        c.polygon([(p(x0, 0)[0], y), (min(p(x1, 0)[0], 3.72), y), (min(p(x1, 0)[0], 3.72), y + h), (p(x0, 0)[0], y + h)], fill=hue((x0 + x1) / 2), color=None, layer=1)
    for mid, half, _ in BANDS:
        for f, shade in ((1.0, 0.45), (0.66, 0.8)):
            if dark or f < 1:
                a, b = p(mid - f * half, 0)[0], p(mid + f * half, 0)[0]
                c.polygon([(a, y), (b, y), (b, y + h), (a, y + h)], fill="ink", color=None, opacity=0.45 + 0.35 * (f < 1) if dark else 0.10, layer=2)
    c.path([(0, y), (3.72, y), (3.72, y + h), (0, y + h)], closed=True, color="ink", width=0.9, layer=3)
    return p


@figure(
    "m2-07-wing-bands",
    size=(5.35, 2.75),
    alt=(
        "Two strips of light, spread by colour from green at 500 nanometres on the left to red at 640 on the right. The upper"
        " strip, without air, has four dark bands: near 521, 550, 564 and 604 nanometres; the last three are marked c, b and a."
        " In the lower strip, with air, the bands are almost gone. A pair of bent arrows on the right joins the strips."
    ))
def draw(c):
    inch(c)
    h = 0.62
    p = strip(c, 1.25, h, True)
    strip(c, 0.0, h, False)
    for mid, _, name in BANDS:
        if name:
            c.text((p(mid, 0)[0], 1.25 + h + 0.13), r"\textbf{" + name + "}")
    for x in (500, 520, 540, 560, 580, 600, 620, 640):
        a = p(x, 0)[0]
        c.segment((a, 0.0), (a, -0.06), width=0.8)
        c.text((a, -0.19), f"{x}")
    c.text((1.86, -0.46), "wavelength of the light (nm)")
    lines(c, (3.95, 1.25 + h / 2), "without air", pos="right", align="left", gap=0)
    lines(c, (3.95, h / 2), "with air", pos="right", align="left", gap=0)
    bend(c, (4.15, 1.36), (4.15, 0.50), up=-0.10, color="ink", width=1.3)
    bend(c, (4.55, 0.50), (4.55, 1.36), up=-0.10, color="ink", width=1.3)

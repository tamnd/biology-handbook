"""M2, Chapter 7, fig:m2-07-ladder. The chain as a staircase of potentials at pH 7, to scale, with protons at three steps."""

from _m2_07 import RED, inch, lines, proton, square
from bhb.figlib import figure, tint

INCH = 2.42  # inches for one volt
# name, potential in volts, x
STEPS = [("NADH", -0.32, 0.62), ("Q", 0.045, 1.72), ("c", 0.254, 3.02), ("O", 0.816, 4.32)]


def y(v):
    return -INCH * v


@figure(
    "m2-07-ladder",
    size=(5.35, 3.55),
    alt=(
        "A staircase with a scale of volts on the left, from minus 0.4 at the top to plus 0.8 at the bottom. NADH stands at"
        " minus 0.32, ubiquinone at plus 0.05, cytochrome c at plus 0.25, oxygen with water at plus 0.82. Long arrows lead down"
        " through three plum boxes: complex I with four protons, complex III with four protons and complex IV with two protons."
        " A short arrow through complex II joins ubiquinone from succinate at plus 0.03, with no proton."
    ))
def draw(c):
    inch(c)
    c.path([(0.0, y(-0.45)), (0.0, y(0.87))], color="ink", width=1.0)
    for k in range(-2, 5):
        v = 0.2 * k
        c.segment((-0.05, y(v)), (0, y(v)), width=0.8)
        c.label((-0.07, y(v)), f"{'+' if k > 0 else '-' if k < 0 else ''}{abs(v):.1f}", pos="left", gap=1)
    c.text((0.0, y(-0.45) + 0.03), "volts", pos="above", gap=0)
    half = 0.27
    for name, v, x in STEPS:
        c.segment((x - half, y(v)), (x + half, y(v)), color=RED, width=2.6, layer=4)
    square(c, (0.44, y(-0.32) + 0.14), r=0.065)
    c.text((1.62, y(0.045) + 0.10), "ubiquinone", pos="right", gap=0)
    c.text((2.97, y(0.254) + 0.10), r"cytochrome \textit{c}", pos="right", gap=0)
    c.label((4.32, y(0.816) - 0.02), r"\mathrm{O_2\,/\,H_2O}", pos="below", gap=2)
    for (k, name, n) in ((0, "I", 4), (1, "III", 4), (2, "IV", 2)):
        (_, va, xa), (_, vb, xb) = STEPS[k], STEPS[k + 1]
        p, q = (xa + half + 0.01, y(va) - 0.02), (xb - half + 0.04, y(vb) + (0.05 if k < 2 else 0.07))
        c.arrow(p, q, color=RED, width=1.7, layer=2)
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.rounded_rect(m[0] - 0.19, m[1] - 0.15, m[0] + 0.19, m[1] + 0.15, 0.06, fill=tint("protein", 0.74), color="protein", width=1.0, layer=3)
        c.text(m, r"\textbf{" + name + "}")
        for j in range(n):
            proton(c, (m[0] + 0.33 + 0.16 * (j % 2), m[1] + 0.16 - 0.16 * (j // 2)))
    # succinate through complex II
    c.segment((0.62 - half, y(0.031)), (0.62 + half, y(0.031)), color="series2", width=2.6)
    c.text((0.62, y(0.031) - 0.03), "succinate", pos="below", color="series2", gap=2)
    c.arrow((0.92, y(0.031)), (1.43, y(0.045)), color=RED, width=1.4, layer=2)
    c.rounded_rect(1.02, y(0.036) - 0.13, 1.29, y(0.036) + 0.13, 0.06, fill=tint("protein", 0.74), color="protein", width=1.0, layer=3)
    c.text((1.155, y(0.036)), r"\textbf{II}")
    c.path([(4.95, y(-0.32)), (4.95, y(0.816))], color="ink", width=1.8, arrow="<->")
    lines(c, (4.88, y(0.12)), r"1.14\,V", pos="left", align="right", gap=0)

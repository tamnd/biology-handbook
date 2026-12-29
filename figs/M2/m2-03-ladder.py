"""M2, Chapter 3, fig:m2-03-ladder. The ladder of potentials at pH 7, to scale, with the lowest potential at the top."""

from _m2_03 import ACID, RED, SUGAR, diamond, inch, lines
from bhb.figlib import figure, tint

INCH = 2.42  # inches for one volt
X0, X1, XT = 0.52, 1.32, 1.42
RUNGS = [(-0.42, "ink", r"\(\mathrm{H^{+}\,/\,H_2}\)", 0.0), (-0.32, "ink", r"\(\mathrm{NAD^{+}\,/\,NADH,\;NADP^{+}\,/\,NADPH}\)", 0.0),
         (-0.19, SUGAR, "pyruvate / lactate", 0.0), (0.03, ACID, "fumarate / succinate", 0.07),
         (0.06, RED, "ubiquinone", -0.07), (0.25, RED, r"cytochrome \(c\)", 0.0), (0.82, "ink", r"\(\mathrm{O_2\,/\,H_2O}\)", 0.0)]


def y(v):
    return -INCH * v


@figure("m2-03-ladder", size=(5.29, 3.6),
        alt="A vertical scale of potentials at pH 7, to scale. From the top: hydrogen at minus 0.42 volts, NAD and NADP at"
            " minus 0.32, pyruvate and lactate at minus 0.19, fumarate and succinate at plus 0.03, ubiquinone at plus"
            " 0.06, cytochrome c at plus 0.25, oxygen and water at plus 0.82. A long bar stands for FAD in enzymes. An"
            " arrow shows that electrons fall downwards.")
def draw(c):
    inch(c)
    c.path([(0.42, y(-0.5)), (0.42, y(0.9))], color="ink", width=1.0)
    for k in range(-2, 5):
        v = 0.2 * k
        c.path([(0.37, y(v)), (0.42, y(v))], color="ink", width=0.8)
        c.label((0.35, y(v)), f"{'+' if v > 0 else '-' if v < 0 else ''}{abs(v):.1f}", pos="left", gap=1)
    c.text((0.42, y(-0.5) + 0.03), "volts", pos="above", gap=0)
    for v, col, name, shift in RUNGS:
        c.path([(X0, y(v)), (X1, y(v))], color=col, width=2.2)
        q = (XT + 0.10 * bool(shift), y(v) + shift)
        if shift:
            c.path([(X1 + 0.02, y(v)), (q[0] - 0.01, q[1])], color=col, width=0.7)
        c.text(q, name, pos="right", gap=1)
        c.label((3.74, q[1]), f"{'+' if v > 0 else '-'}{abs(v):.2f}", pos="left", gap=0)
    # FAD has a bar
    c.rounded_rect(3.88, y(0.15), 4.00, y(-0.47), 0.03, fill=tint("protein", 0.6), color="protein", width=0.9)
    diamond(c, (3.94, y(-0.16)), full=False, r=0.085, word=None)
    lines(c, (4.06, y(-0.16)), "FAD in|enzymes", pos="right", align="left", gap=1)
    c.path([(5.08, y(-0.42)), (5.08, y(0.82))], color="ink", width=2.0, arrow="->")
    lines(c, (5.02, y(0.50)), "electrons|fall", pos="left", align="right", gap=1)

"""B1, Chapter 5, fig:b1-05-electron-ends (section 4). One chain in the membrane with two ends: oxygen and nitrate."""

from _b1_05 import PALE, SHADE, say, w
from bhb.figlib import figure

W, H = w(1), 3.3
PANELS = 2
LOW, UP = -0.20, 0.20


def chain(c, xs, last, taker, left, protons, square=False):
    """The membrane from x = -2.5 to 2.5, the machines at xs, the last one in a tint."""
    c.view(-2.62, 2.62, -0.78, 0.60)
    for y in (LOW, UP):
        c.path([(-2.5, y), (2.5, y)], color="ink", width=0.8)
    c.polygon([(-2.5, LOW), (2.5, LOW), (2.5, UP), (-2.5, UP)], fill=PALE, color=None)
    for x in xs:
        if x == last and square:
            c.rounded_rect(x - 0.24, -0.25, x + 0.24, 0.25, 0.05, fill=SHADE, color="ink", width=1.0)
            continue
        c.circle((x, 0), 0.25, fill=SHADE if x == last else "white", color="ink", width=1.0)
    c.path([(-1.90, -0.52), (xs[0] - 0.02, -0.05)], color="accent", width=1.7, arrow="->")
    for a, b in zip(xs, xs[1:], strict=False):
        c.arrow((a + 0.05, 0), (b - 0.05, 0), color="accent", width=1.7)
    c.path([(last + 0.04, -0.05), (last + 0.34, -0.50)], color="accent", width=1.7, arrow="->")
    say(c, -1.96, -0.60, "food", pos="left")
    c.text((last + 0.42, -0.60), r"\strut " + taker + r"$\;\rightarrow\;$" + left, pos="right")
    for x in protons:
        c.arrow((x, 0.27), (x, 0.52), color="ink", width=1.2)
    say(c, -2.5, 0.42, "protons out", pos="right")


@figure("b1-05-electron-ends", size=(W, H), aspect="equal", panels=PANELS, cols=1,
        alt="Two strips of membrane. In panel a, food gives electrons to a row of three round carriers. The line of the electrons ends at oxygen, which becomes "
            "water, and four arrows show protons that leave the cell. In panel b the line ends at another machine, drawn square, where nitrate becomes nitrite, and "
            "two arrows show protons.")
def ends(a, b):
    chain(a, (-1.2, -0.2, 0.8), 0.8, r"$\mathrm{O_2}$", r"$\mathrm{H_2O}$", (-1.28, -1.12, 0.72, 0.88))
    a.caption = "with oxygen"
    chain(b, (-1.2, -0.2, 0.8), 0.8, r"$\mathrm{NO_3^-}$", r"$\mathrm{NO_2^-}$", (-1.28, -1.12), square=True)
    b.caption = "with nitrate"

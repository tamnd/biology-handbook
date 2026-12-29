"""A2, Chapter 15, fig:a2-15-one-start (section 1). The shared start with two pairs of ducts, and the two plans that come from it."""

from _a2_15 import MULLER, SHADE, UTERUS, WOLFF, closed, curve, head, lead, line, num, oval, ovary, put, say, testis, w
from bhb.figlib import figure

PANELS = 4           # the numbers 1 to 4 in the drawing are the four steps
W, H = w(1), 3.55
WOLFF_DUCT = [(0.47, 0.52), (0.50, 0.25), (0.44, -0.05), (0.26, -0.30), (0.10, -0.52)]
MULLER_DUCT = [(0.64, 0.56), (0.68, 0.20), (0.58, -0.12), (0.26, -0.18), (0.05, -0.34), (0.035, -0.56)]


def duct(c, f, pts, color, gone=False):
    if gone:
        c.path(f(curve(pts, 60)), color=color, width=1.1, dash="dotted")
    else:
        c.spline(f(pts), color=color, width=2.6, cap="round")


@figure("a2-15-one-start", size=(W, H), aspect="equal",
        alt="Three schematic drawings of the same organs, with the numbers of the steps. 1, top middle, the shared start: two gonads, and beside each two ducts, one blue and one orange. "
            "2, two arrows part below it, the left one with the words SRY is read, the right one with other genes. 3, bottom left, the plan with testes: two testes, the blue ducts are kept, "
            "and the orange ones are dotted and gone. 4, bottom right, the plan with ovaries: two ovaries, the orange ducts are kept and join in the middle to a uterus, and the blue ones are dotted and gone.")
def one_start(c):
    c.view(0, W, 0, H)
    x, y, s = W / 2, 2.72, 0.96
    num(c, x - 1.12, y + 0.66, 1)
    head(c, x, y + 0.71, "the shared start")
    for flip in (False, True):
        f = put(x, y, s, flip)
        duct(c, f, MULLER_DUCT, MULLER)
        duct(c, f, WOLFF_DUCT, WOLFF)
        c.polygon(f(oval(0.24, 0.24, 0.115, 0.185, tilt=-8)), fill=SHADE, color="ink", width=1.0)
    lead(c, (x - 0.22, y + 0.22), (x - 0.92, y + 0.22))
    say(c, x - 0.94, y + 0.22, "gonad", pos="left")
    lead(c, (x + 0.655, y + 0.20), (x + 0.92, y + 0.28))
    say(c, x + 0.94, y + 0.28, "Müllerian duct", pos="right", color=MULLER)
    lead(c, (x + 0.40, y - 0.09), (x + 0.92, y - 0.22))
    say(c, x + 0.94, y - 0.22, "Wolffian duct", pos="right", color=WOLFF)

    num(c, x, 1.83, 2)
    c.arrow((x - 0.42, 2.12), (x - 0.86, 1.62), color="ink", width=1.8)
    c.arrow((x + 0.42, 2.12), (x + 0.86, 1.62), color="ink", width=1.8)
    say(c, x - 0.86, 1.92, r"\textit{SRY} is read", pos="left")
    say(c, x + 0.86, 1.92, "other genes", pos="right")

    x, y = 1.18, 0.72
    num(c, 0.13, 1.47, 3)
    head(c, x + 0.02, 1.47, "plan with testes")
    for flip in (False, True):
        f = put(x, y, s, flip)
        duct(c, f, MULLER_DUCT, MULLER, gone=True)
        duct(c, f, WOLFF_DUCT, WOLFF)
        testis(c, *f([(0.24, 0.24)])[0], 0.46, flip)
    lead(c, (x + 0.22, y + 0.10), (x + 0.15, y - 0.03))
    say(c, x, y - 0.12, "testis")
    say(c, x, 0.09, "pipe for sperm", color=WOLFF)

    x = 4.05
    num(c, 3.02, 1.47, 4)
    head(c, x + 0.05, 1.47, "plan with ovaries")
    body = put(x, y - 0.11, 0.78)
    for flip in (False, True):
        f = put(x, y, s, flip)
        duct(c, f, WOLFF_DUCT, WOLFF, gone=True)
        tube = [(0.25, 0.20), (0.36, 0.46), (0.58, 0.52), (0.68, 0.36), (0.66, 0.22)]
        c.spline(f(tube), color=MULLER, width=2.6, cap="round")
        for d in (-0.09, -0.03, 0.03, 0.09):
            c.spline(f([(0.66, 0.24), (0.66 + d, 0.13)]), color=MULLER, width=1.2, cap="round")
        ovary(c, *f([(0.52, 0.02)])[0], 0.17, 0.12, follicles=False)
        c.circle(f([(0.49, 0.03)])[0], 0.035, fill="white", color="ink", width=0.6)
        c.circle(f([(0.57, 0.0)])[0], 0.028, fill="white", color="ink", width=0.6)
    c.polygon(closed(body(UTERUS), 6), fill="#FBE3CF", color=MULLER, width=2.2)
    c.path(body([(-0.16, 0.24), (0.16, 0.24), (0.0, -0.05), (0.0, -0.44)][:3]), color=MULLER, width=0.8, closed=True, fill="white")
    say(c, x, 0.09, "uterus", color=MULLER)
    lead(c, (x + 0.58, y - 0.04), (x + 0.66, y - 0.22))
    say(c, x + 0.70, y - 0.32, "ovary")

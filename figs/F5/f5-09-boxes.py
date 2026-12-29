"""F5, Chapter 9, fig:f5-09-boxes (section 1). The story of prey and hunters as boxes and arrows."""

from _f5_09 import CODE, HUNTER, PREY, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(0.95), 2.0)


@figure("f5-09-boxes", size=SIZE,
        alt="Two boxes, prey and hunters. Births flow into each box, eaten prey and dead hunters flow out. A dashed arrow"
            " with a minus runs from the hunters to the prey, and one with a plus from the prey to the hunters.")
def boxes(c):
    sheet(c, *SIZE)
    mid = 0.92
    for x0, name, letter, color in ((0.95, "prey", "$x$", PREY), (3.05, "hunters", "$y$", HUNTER)):
        c.rounded_rect(x0, mid - 0.33, x0 + 0.95, mid + 0.33, 0.09, color=color, width=1.2, fill="white")
        words(c, x0 + 0.475, mid + 0.12, name, color=color)
        words(c, x0 + 0.475, mid - 0.13, letter, color=color)
    # the flows of the prey
    c.segment((0.1, mid), (0.95, mid), width=1.3, arrow="->")
    words(c, 0.5, mid + 0.35, "births")
    words(c, 0.5, mid + 0.15, "$a x$")
    c.segment((1.2, mid - 0.33), (1.2, 0.14), width=1.3, arrow="->")
    words(c, 1.12, 0.36, "eaten", pos="left")
    words(c, 1.28, 0.36, "$b x y$", pos="right")
    # the flows of the hunters
    c.segment((3.3, 0.14), (3.3, mid - 0.33), width=1.3, arrow="->")
    words(c, 3.22, 0.36, "births", pos="left")
    words(c, 3.38, 0.36, "$d x y$", pos="right")
    c.segment((4.0, mid), (4.85, mid), width=1.3, arrow="->")
    words(c, 4.42, mid + 0.35, "deaths")
    words(c, 4.42, mid + 0.15, "$c y$")
    # the influences
    c.path([(3.4, mid + 0.33), (3.4, 1.6), (1.55, 1.6), (1.55, mid + 0.35)], width=0.9, dash="dashed", arrow="->")
    words(c, 2.475, 1.73, "eat them: $-$")
    c.segment((1.9, mid), (3.03, mid), width=0.9, dash="dashed", arrow="->")
    words(c, 2.475, mid + 0.14, "feed them: $+$")

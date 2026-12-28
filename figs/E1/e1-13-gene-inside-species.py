"""E1, Chapter 13, fig:e1-13-gene-inside-species (06-how-sure-is-a-branch.md). Three copies of one gene on their way back through the
populations of human, chimpanzee and gorilla. The drawing shows the idea; its lengths are not measured."""

from _e1_13 import say, time_arrow, w
from bhb.figlib import figure, tint

W, H = w(1), 3.3
TOP = 2.86
WIDE = 0.40
TUBES = [[(0.36, TOP), (0.36, 2.25), (0.74, 1.90)], [(1.12, TOP), (1.12, 2.25), (0.74, 1.90)], [(0.74, 1.90), (0.74, 1.30), (1.23, 0.86)],
         [(1.88, TOP), (1.88, 1.40), (1.23, 0.86)], [(1.23, 0.86), (1.23, 0.10)]]


def tubes(c, x0):
    for color, wide in ((tint("muted", 0.25), WIDE * 72 + 1.8), (tint("muted", 0.80), WIDE * 72)):
        for t in TUBES:
            c.path([(x0 + x, y) for x, y in t], color=color, width=wide)
        for x, y in ((0.74, 1.90), (1.23, 0.86)):
            c.circle((x0 + x, y), wide / 144, fill=color, color=None)
    for x in (0.36, 1.12, 1.88):
        say(c, x0 + x, TOP + 0.13, {0.36: "human", 1.12: "chimpanzee", 1.88: "gorilla"}[x])


def gene(c, x0, pts, color):
    c.spline([(x0 + x, y) for x, y in pts], color=color, width=1.8, cap="round")


def meet(c, x0, x, y):
    c.circle((x0 + x, y), 0.045, fill="ink", color="white", width=0.8)


@figure("e1-13-gene-inside-species", size=(W, H), aspect="equal",
        alt="Two panels. Each shows a species tree as wide grey tubes that end in human, chimpanzee and gorilla; the "
            "human and the chimpanzee tube part last. Thin lines inside the tubes show the copies of one gene. In panel a"
            " the lines of human and chimpanzee meet inside their shared tube, and the gorilla line joins below. In panel"
            " b both lines pass through the shared tube without meeting, and in the older population the chimpanzee line "
            "meets the gorilla line first.")
def gene_inside_species(c):
    c.view(0, W, 0, H)
    a, b = 0.52, 3.02
    tubes(c, a)
    gene(c, a, [(0.40, TOP), (0.33, 2.55), (0.36, 2.26), (0.60, 2.00), (0.68, 1.80), (0.74, 1.58)], "series1")
    gene(c, a, [(1.08, TOP), (1.15, 2.55), (1.11, 2.27), (0.88, 2.02), (0.82, 1.80), (0.74, 1.58)], "series2")
    gene(c, a, [(0.74, 1.58), (0.76, 1.32), (1.00, 1.05), (1.17, 0.82), (1.23, 0.45)], "ink")
    gene(c, a, [(1.85, TOP), (1.92, 2.3), (1.86, 1.8), (1.87, 1.42), (1.60, 1.15), (1.32, 0.86), (1.23, 0.45)], "series3")
    gene(c, a, [(1.23, 0.45), (1.23, 0.10)], "ink")
    meet(c, a, 0.74, 1.58)
    meet(c, a, 1.23, 0.45)
    tubes(c, b)
    gene(c, b, [(0.40, TOP), (0.33, 2.55), (0.36, 2.26), (0.58, 1.98), (0.64, 1.60), (0.66, 1.28), (0.92, 1.02), (1.11, 0.78), (1.13, 0.50),
                (1.20, 0.28)], "series1")
    gene(c, b, [(1.08, TOP), (1.15, 2.55), (1.11, 2.27), (0.88, 2.00), (0.83, 1.60), (0.85, 1.34), (1.06, 1.12), (1.22, 0.92),
                (1.30, 0.60)], "series2")
    gene(c, b, [(1.85, TOP), (1.92, 2.3), (1.86, 1.8), (1.87, 1.42), (1.62, 1.18), (1.38, 0.92), (1.30, 0.60)], "series3")
    gene(c, b, [(1.30, 0.60), (1.28, 0.44), (1.20, 0.28)], "ink")
    gene(c, b, [(1.20, 0.28), (1.20, 0.10)], "ink")
    meet(c, b, 1.30, 0.60)
    meet(c, b, 1.20, 0.28)
    say(c, a - 0.10, H - 0.10, "(a)", pos="right")
    say(c, b - 0.10, H - 0.10, "(b)", pos="right")
    time_arrow(c, (0.12, 0.15), (0.12, TOP), "time", "right", at=(0.14, 1.25))

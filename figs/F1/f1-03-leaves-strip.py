"""F1, Chapter 3, fig:leaves-strip. Six panels building the estimate of the leaves on a tree, from one twig up to the
whole tree, then the product and the answer with its range.
"""

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure


def _twig(c):
    c.segment((0.5, 0.15), (0.5, 0.7), color="ink", width=0.8)
    for dx, dy in ((-0.18, 0.35), (0.18, 0.45), (-0.15, 0.6), (0.17, 0.65)):
        c.point((0.5 + dx, dy), color="accent", r=1.8)
    c.text((0.5, 0.95), "$40$", pos="center", size="normalsize", color="ink")


def _branch(c):
    c.segment((0.15, 0.3), (0.85, 0.5), color="ink", width=0.9)
    for t in (0.25, 0.45, 0.65, 0.85):
        x = 0.15 + t * 0.7
        c.segment((x, 0.3 + t * 0.2), (x, 0.3 + t * 0.2 + 0.18), color="muted", width=0.5)
    c.text((0.5, 0.95), "$20$", pos="center", size="normalsize", color="ink")


def _limb(c):
    c.segment((0.15, 0.25), (0.85, 0.55), color="ink", width=1.1)
    for t in (0.3, 0.55, 0.8):
        x = 0.15 + t * 0.7
        y = 0.25 + t * 0.3
        c.segment((x, y), (x - 0.12, y + 0.2), color="muted", width=0.6)
        c.segment((x, y), (x + 0.12, y + 0.2), color="muted", width=0.6)
    c.text((0.5, 0.95), "$20$", pos="center", size="normalsize", color="ink")


def _tree(c):
    c.segment((0.5, 0.1), (0.5, 0.45), color="ink", width=1.3)
    for dx in (-0.3, -0.12, 0.08, 0.28):
        c.segment((0.5, 0.4), (0.5 + dx, 0.7), color="muted", width=0.8)
    c.text((0.5, 0.95), "$6$", pos="center", size="normalsize", color="ink")


def _multiply(c):
    c.text((0.5, 0.75), "$40$", pos="center", size="small", color="ink")
    c.text((0.5, 0.55), "$\\times\\,20$", pos="center", size="small", color="ink")
    c.text((0.5, 0.35), "$\\times\\,20$", pos="center", size="small", color="ink")
    c.text((0.5, 0.15), "$\\times\\,6$", pos="center", size="small", color="ink")


def _answer(c):
    c.text((0.5, 0.6), "$\\approx 10^{5}$", pos="center", size="large", color="accent")
    c.text((0.5, 0.25), "$6\\times10^{3}$ to $1.5\\times10^{6}$", pos="center", size="footnotesize", color="muted")


@figure("f1-03-leaves-strip", size=(w(0.9), 2.1), panels=6, cols=6, aspect="auto",
        alt="A strip of six panels, left to right, building the estimate of the leaves on a tree. Panel one: a single"
            " twig carrying about 40 leaves. Panel two: a small branch carrying about 20 twigs. Panel three: a limb"
            " carrying about 20 branches. Panel four: the whole tree carrying about 6 limbs. Panel five: the four"
            " numbers multiplied, 40 times 20 times 20 times 6. Panel six: the answer, about 100000 leaves, with a"
            " range from about 6000 to about 1500000.")
def leaves_strip(cs):
    a, b, d, e, f, g = cs
    _twig(a); a.caption = "one twig"
    _branch(b); b.caption = "one branch"
    _limb(d); d.caption = "one limb"
    _tree(e); e.caption = "the tree"
    _multiply(f); f.caption = "multiply"
    _answer(g); g.caption = "the leaves"

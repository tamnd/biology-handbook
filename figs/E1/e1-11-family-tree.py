"""E1, Chapter 11, fig:e1-11-family-tree (02-counting-shared-copies.md). Relatedness in a family, one half for each
step."""

from fractions import Fraction as F

from _e1_11 import CODE, sheet, w, words  # noqa: F401
from bhb.figlib import figure

R = 0.27
WHO = {  # name: x, y, the relatedness to "self"
    "grandmother": (8.0, 7.0, F(1, 4)), "grandfather": (10.4, 7.0, F(1, 4)),
    "father": (4.2, 4.3, F(1, 2)), "mother": (7.0, 4.3, F(1, 2)),
    "aunt": (10.4, 4.3, F(1, 4)), "her husband": (12.6, 4.3, F(0)),
    "half sister": (1.4, 1.5, F(1, 4)), "self": (4.4, 1.5, F(1)), "full sister": (6.8, 1.5, F(1, 2)),
    "cousin": (11.5, 1.5, F(1, 8)),
}


@figure("e1-11-family-tree", size=(w(1), 7.6 / 2.54), aspect="equal",
        alt="A family tree with three rows. Top row: two grandparents. Middle row: a father who married in, the mother,"
            " her sister and the husband of the sister. Bottom row: a half sister at the left, then you as a filled"
            " accent circle, your full sister, and a cousin. Numbers under the names give the relatedness to you: mother"
            " one half, father one half, aunt one quarter, grandparents one quarter, full sister one half, half sister"
            " one quarter, cousin one eighth, husband of the aunt 0.")
def family_tree(c):
    h = F(1, 2)
    assert 2 * h**2 == WHO["full sister"][2] and h**2 == WHO["half sister"][2] and 2 * h**3 == WHO["aunt"][2]
    assert 2 * h**4 == WHO["cousin"][2] and h**2 == WHO["grandmother"][2]
    sheet(c, 13.4, 7.6)
    kw = dict(color="muted", width=1.0)
    for a, b, bar, kids in (("grandmother", "grandfather", 5.2, ("mother", "aunt")),
                            ("father", "mother", 2.45, ("self", "full sister")),
                            ("aunt", "her husband", 2.45, ("cousin",))):
        (xa, y, _), (xb, _, _) = WHO[a], WHO[b]
        mid = (xa + xb) / 2
        c.segment((xa + R, y), (xb - R, y), **kw)
        c.segment((mid, y), (mid, bar), **kw)
        xs = [WHO[k][0] for k in kids]
        c.segment((min(*xs, mid), bar), (max(*xs, mid), bar), **kw)
        for k in kids:
            c.segment((WHO[k][0], bar), (WHO[k][0], WHO[k][1] + R), **kw)
    x, y, _ = WHO["father"]
    c.path([(x - R, y), (WHO["half sister"][0], y), (WHO["half sister"][0], WHO["half sister"][1] + R)], **kw)
    for name, (x, y, r) in WHO.items():
        me = name == "self"
        c.circle((x, y), R, fill="accent" if me else "white", width=1.1)
        words(c, x, y - 0.55, name, color="accent" if me else "ink")
        shown = str(r) if r.denominator == 1 else rf"\frac{{{r.numerator}}}{{{r.denominator}}}"
        c.label((x, y - 1.08), shown, pos="center", color="accent" if me else "ink")

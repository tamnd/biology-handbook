"""L1, Chapter 8, fig:l1-08-mice-and-ants. Two paths between rodents and ants (Brown and Davidson 1977; Davidson, Inouye and
Brown 1984). Our own drawing."""

from _l1_08 import CODE, ant, herb, rodent, say, sign, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.3


@figure("l1-08-mice-and-ants", size=(W, H), aspect="equal",
        alt="A rodent and an ant above, a plant with large seeds and one with small seeds below. Solid arrows: large seeds to the rodent, small seeds to the ant and to the rodent. Dashed arrows"
            " with a minus: rodent to large-seeded plant, large-seeded to small-seeded plant. Dashed arrow with a plus: rodent to ant.")
def mice_and_ants(c):
    c.view(0, W, 0, H)
    left, right, up, down = 1.05, 4.20, 2.55, 0.45
    rodent(c, left + 0.05, up, 0.72)
    ant(c, right, up + 0.18, 0.72)
    say(c, left, up + 0.55, "rodents")
    say(c, right, up + 0.60, "ants")
    herb(c, left, down, 0.72, big=True)
    herb(c, right, down, 0.72, big=False)
    say(c, left, down - 0.16, "plants with large seeds")
    say(c, right, down - 0.16, "plants with small seeds")
    c.path([(left + 0.13, 1.42), (left + 0.13, up - 0.10)], color="ink", width=1.5, arrow="->")
    c.path([(right + 0.10, 1.42), (right + 0.10, up - 0.16)], color="ink", width=1.5, arrow="->")
    c.path([(right - 0.42, 1.24), (left + 0.62, up - 0.02)], color="ink", width=1.5, arrow="->")
    c.path([(left - 0.13, up - 0.10), (left - 0.13, 1.42)], color="ink", width=1.2, dash="dashed", arrow="->")
    sign(c, left - 0.13, 1.98, "-")
    c.path([(left + 0.45, 0.72), (right - 0.42, 0.72)], color="ink", width=1.2, dash="dashed", arrow="->")
    sign(c, (left + right) / 2, 0.72, "-")
    c.path([(left + 0.62, up + 0.20), (right - 0.50, up + 0.20)], color="ink", width=1.2, dash="dashed", arrow="->")
    sign(c, (left + right) / 2, up + 0.20, "+")
    say(c, (left + right) / 2, up + 0.45, "after some years")
    say(c, (left + right) / 2, 0.48, "crowd out")

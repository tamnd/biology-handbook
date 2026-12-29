"""M1, Chapter 10, fig:m1-10-equal-ends (section 3). One reaction with and without its enzyme: the same ends, another hill."""

from _m1_10 import GREY, route, say, w
from bhb.figlib import figure

W, H = w(0.9), 3.05
A, B = 0.72, 0.52


@figure("m1-10-equal-ends", size=(W, H), aspect="equal",
        alt="An energy diagram, with the free energy up the page and the course of the reaction along it. At the left a level marked fumarate and water, at the "
            "right a slightly lower level marked malate. A high thin grey hill joins them, marked without the enzyme. A much lower plum path, marked with "
            "fumarase, joins the same two levels and has a small dip before and after its top. Two dashed lines carry the end levels across, and a small "
            "double arrow between them at the right is marked with Delta G.")
def equal_ends(c):
    c.view(0, W, 0, H)
    c.arrow((0.20, 0.30), (0.20, H - 0.06), width=0.9)
    c.arrow((0.20, 0.30), (W - 0.04, 0.30), width=0.9)
    say(c, 0.44, H - 0.12, "free energy", pos="right", gap=0)
    say(c, (W + 0.20) / 2, 0.14, "course of the reaction")
    c.path([(1.42, A), (W - 0.30, A)], color="muted", width=0.7, dash="dashed")
    c.path([(0.46, B), (3.30, B)], color="muted", width=0.7, dash="dashed")
    route(c, [(0.46, A), (1.30, A), (2.42, 2.78), (3.42, B), (4.12, B)], GREY, 1.4)
    route(c, [(0.46, A), (1.30, A), (1.66, A - 0.10), (2.42, 1.32), (3.10, B - 0.08), (3.50, B), (4.12, B)], "protein", 2.2)
    x = W - 0.40
    c.arrow((x, B), (x, A), both=True, width=0.9)
    say(c, x, A + 0.15, r"$\Delta G$")
    say(c, 0.46, A + 0.32, "fumarate", pos="right", gap=0)
    say(c, 0.46, A + 0.14, "and water", pos="right", gap=0)
    say(c, 3.62, A + 0.15, "malate")
    say(c, 2.80, 2.50, "without the enzyme", pos="right", gap=0)
    say(c, 2.42, 1.46, "with fumarase", color="protein")

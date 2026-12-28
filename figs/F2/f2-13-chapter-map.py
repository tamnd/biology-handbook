"""F2, Chapter 13, fig:chapter-map. The five stops of the chapter."""

from _f2_13 import CODE, balance, blood_icon, flask, hand, one, w
from _f2_kit import chapter_map as stops_map
from bhb.figlib import figure


def both_ways(c, color):
    flask(c, 0, -0.32, 0.56, full=0.45)
    c.arrow((-0.32, -0.22), (0.34, -0.22), color="accent", width=1.0)
    c.arrow((0.32, -0.5), (-0.34, -0.5), width=1.0)


def constant(c, color):
    c.label((0, 0.6), r"K", color="accent")
    one(c, (0, 0.05), "C", r=0.16)
    c.segment((-0.6, -0.22), (0.6, -0.22), width=1.1)
    one(c, (-0.24, -0.52), "A", r=0.16)
    one(c, (0.24, -0.52), "B", r=0.16)


def quotient(c, color):
    c.segment((-0.9, -0.15), (0.9, -0.15), width=1.1)
    c.segment((0.5, -0.4), (0.5, 0.1), color="accent", width=1.8)
    c.label((0.5, 0.42), r"K", color="accent")
    c.point((-0.6, -0.15), color="ink", r=2.2)
    c.label((-0.6, 0.2), r"Q")
    c.arrow((-0.45, -0.42), (0.32, -0.42), width=1.0)


def push(c, color):
    left, _ = balance(c, 0.08, 0.3, 0.6, 0.18, hang=0.45, foot=1.0, plate=0.26)
    hand(c, left[0], left[1] + 0.04, 0.8)


@figure("f2-13-chapter-map", size=(w(1), 1.6),
        alt="A path with five stops, left to right. Nothing seems to change, a flask with arrows running both ways"
            " inside it. The equilibrium constant, the letter K above a fraction of products over reactants. The"
            " reaction quotient, a number line with Q on it and an arrow towards K. The reply to a change, a balance"
            " beam tipped by a hand. Equilibrium in the body, a red blood cell between a lung and a muscle. The last"
            " stop is drawn a little larger.")
def chapter_map(c):
    stops_map(c, [(r"Nothing seems\\to change", both_ways), (r"The equilibrium\\constant", constant),
                  (r"The reaction\\quotient", quotient), (r"The reply\\to a change", push),
                  (r"Equilibrium\\in the body", blood_icon)], r=0.4)

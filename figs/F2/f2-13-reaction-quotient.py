"""F2, Chapter 13, fig:reaction-quotient. A number line for Q with the target K, and the direction of reaction."""

from _f2_13 import CODE, w  # noqa: F401
from bhb.figlib import figure

X0, X1 = 0.6, 9.4
XK = 5.0
Y = 1.4


@figure("f2-13-reaction-quotient", size=(w(0.85), 2.1), aspect="auto",
        alt="A horizontal number line for the reaction quotient Q, low on the left and high on the right. A fixed"
            " mark part way along is labelled K, the target. A point to the left of K is labelled Q less than K, with"
            " an arrow pointing right towards K and a note the reaction runs forwards. A point to the right of K is"
            " labelled Q greater than K, with an arrow pointing left towards K and a note the reaction runs"
            " backwards. At K itself a small label reads at equilibrium.")
def reaction_quotient(c):
    c.path([(X0, Y), (X1, Y)], color="ink", width=1.0, arrow="->")
    c.label((X1, Y), r"Q", pos="right", size="footnotesize", color="ink")
    # the target K
    c.segment((XK, Y - 0.28), (XK, Y + 0.28), color="accent", width=1.2)
    c.point((XK, Y), color="accent", r=2.0)
    c.label((XK, Y + 0.32), r"K", pos="above", size="footnotesize", color="accent")
    c.text((XK, Y + 0.62), "the target", pos="above", size="footnotesize", color="mutedtext")
    c.text((XK, Y - 0.42), "at equilibrium", pos="below", size="footnotesize", color="mutedtext")
    # Q < K, runs forwards
    xl = 2.3
    c.point((xl, Y), color="ink", r=1.8)
    c.label((xl, Y - 0.1), r"Q<K", pos="below", size="footnotesize", color="ink")
    c.arrow((xl + 0.25, Y + 0.3), (XK - 0.4, Y + 0.3), color="ink", width=0.9)
    c.text((xl + 1.1, Y + 0.6), "runs forwards", pos="above", size="footnotesize", color="ink")
    # Q > K, runs backwards
    xr = 7.7
    c.point((xr, Y), color="ink", r=1.8)
    c.label((xr, Y - 0.1), r"Q>K", pos="below", size="footnotesize", color="ink")
    c.arrow((xr - 0.25, Y + 0.3), (XK + 0.4, Y + 0.3), color="ink", width=0.9)
    c.text((xr - 1.0, Y + 0.6), "runs backwards", pos="above", size="footnotesize", color="ink")

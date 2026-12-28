"""F2, Chapter 13, fig:reaction-quotient. A number line for Q with the target K, and the direction of reaction."""

from _f2_13 import CODE, w
from bhb.figlib import figure


@figure("f2-13-reaction-quotient", size=(w(0.85), 1.7),
        alt="A horizontal number line for the reaction quotient Q, low on the left and high on the right. A fixed"
            " mark part way along is labelled K, the target. A point to the left of K is labelled Q less than K, with"
            " an arrow pointing right towards K and a note the reaction runs forwards. A point to the right of K is"
            " labelled Q greater than K, with an arrow pointing left towards K and a note the reaction runs"
            " backwards. At K itself a small label reads at equilibrium.")
def reaction_quotient(c):
    c.arrow((-2.05, 0), (2.1, 0), width=1.1)
    c.label((2.12, 0), r"Q", pos="right")
    c.segment((0, -0.18), (0, 0.42), color="accent", width=2.0)
    c.label((0, 0.62), r"K", pos="above", color="accent")
    c.text((0, 0.45), "the target", pos="above", color="accent")
    c.text((0, -0.2), "at equilibrium", pos="below")
    for k, sign, words in ((-1, r"Q<K", "runs forwards"), (1, r"Q>K", "runs backwards")):
        c.point((1.75 * k, 0), color="ink", r=2.6)
        c.label((1.75 * k, -0.08), sign, pos="below")
        c.arrow((1.62 * k, 0.17), (0.12 * k, 0.17), color="accent", width=1.8)
        c.text((1.0 * k, 0.24), words, pos="above")

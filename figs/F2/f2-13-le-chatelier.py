"""F2, Chapter 13, fig:le-chatelier. A system at equilibrium answers a push by shifting to reduce the change."""

from _f2_13 import CODE, beam, pan, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-13-le-chatelier", size=(w(0.95), 2.9), aspect="auto", panels=2,
        alt="Two panels, each a balance beam over the reaction A plus B gives C. In the left panel, labelled add"
            " reactant, a hand drops extra A and B onto the left pan; an arrow shows the beam tipping so the reaction"
            " runs to the right, making more C. In the right panel, labelled raise the pressure, a piston squeezes"
            " the gas into a smaller space; because the right side has fewer gas molecules, an arrow shows the"
            " reaction running to the right, towards the side with fewer molecules. A note under both reads the"
            " system shifts to reduce the change.")
def le_chatelier(c1, c2):
    # left panel: add reactant
    left, right = beam(c1, 2.2, 2.3, tilt=-0.4, half=1.3)
    pan(c1, left)
    pan(c1, right)
    c1.text((left[0], left[1] - 0.68), "A + B", pos="center", size="footnotesize", color="ink")
    c1.text((right[0], right[1] - 0.68), "C", pos="center", size="footnotesize", color="ink")
    # a hand dropping more A and B
    c1.arrow((left[0], 3.5), (left[0], left[1] + 0.2), color="accent", width=0.9)
    c1.text((left[0], 3.7), "add A, B", pos="above", size="footnotesize", color="accent")
    c1.arrow((1.5, 0.75), (2.9, 0.75), color="ink", width=0.9)
    c1.text((2.2, 3.95), "add reactant", pos="above", size="footnotesize", color="ink")
    c1.text((2.2, 0.5), "runs to the right", pos="below", size="footnotesize", color="mutedtext")
    # right panel: raise the pressure
    c2.rounded_rect(1.5, 0.8, 2.9, 2.6, 0.08, color="ink", width=0.9)
    c2.region([(1.55, 0.85), (2.85, 0.85), (2.85, 2.1), (1.55, 2.1)], color="muted", k=0.4)
    c2.path([(1.5, 2.1), (2.9, 2.1)], color="ink", width=1.2)        # the piston face
    c2.arrow((2.2, 3.2), (2.2, 2.25), color="accent", width=1.0)
    c2.text((2.2, 3.4), "squeeze", pos="above", size="footnotesize", color="accent")
    c2.text((2.2, 1.45), "A + B", pos="center", size="footnotesize", color="ink")
    c2.text((2.2, 1.1), "to C", pos="center", size="footnotesize", color="mutedtext")
    c2.arrow((1.7, 1.28), (2.7, 1.28), color="ink", width=0.9)
    c2.text((2.2, 3.95), "raise the pressure", pos="above", size="footnotesize", color="ink")
    c2.text((2.2, 0.5), "towards fewer molecules", pos="below", size="footnotesize", color="mutedtext")

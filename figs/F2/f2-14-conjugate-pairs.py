"""F2, Chapter 14, fig:conjugate-pairs. The two conjugate pairs of the acetic acid reaction."""

from _f2_14 import CODE, proton, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-14-conjugate-pairs", size=(w(0.95), 2.7), aspect="auto",
        alt="The reaction acetic acid plus water gives hydronium ion plus acetate ion, written across the middle."
            " Below it, two linking brackets mark the conjugate pairs. One bracket joins acetic acid on the left to"
            " the acetate ion on the right, labelled acid and conjugate base, tied by the loss of a proton. A second"
            " bracket joins water on the left to the hydronium ion on the right, labelled base and conjugate acid,"
            " tied by the gain of a proton. A small circle marked H plus sits on each bracket to show the proton that"
            " moves.")
def conjugate_pairs(c):
    y = 2.1
    xs = [0.9, 2.6, 4.9, 6.7]
    terms = [r"\mathrm{CH_3COOH}", r"\mathrm{H_2O}", r"\mathrm{H_3O^+}", r"\mathrm{CH_3COO^-}"]
    for x, t in zip(xs, terms):
        c.label((x, y), t, pos="center", size="footnotesize", color="ink")
    c.label((1.75, y), "+", pos="center", size="footnotesize", color="mutedtext")
    c.label((5.8, y), "+", pos="center", size="footnotesize", color="mutedtext")
    c.label((3.75, y), r"\rightleftharpoons", pos="center", size="footnotesize", color="ink")
    # pair 1: acetic acid (left) to acetate (far right): acid / conjugate base
    c.brace((xs[3], y - 0.35), (xs[0], y - 0.35), color="accent", amplitude=5.0)
    c.text((1.0, y - 1.0), "acid", pos="center", size="footnotesize", color="accent")
    c.text((6.7, y - 1.0), "conjugate base", pos="center", size="footnotesize", color="accent")
    proton(c, 3.8, y - 0.78)
    # pair 2: water (left) to hydronium (right): base / conjugate acid
    c.brace((xs[2], y - 0.2), (xs[1], y - 0.2), color="muted", amplitude=4.0)
    c.text((2.6, y - 0.62), "base", pos="center", size="footnotesize", color="muted")
    c.text((4.9, y - 0.62), "conjugate acid", pos="center", size="footnotesize", color="muted")

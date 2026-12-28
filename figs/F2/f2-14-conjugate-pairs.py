"""F2, Chapter 14, fig:conjugate-pairs. The two conjugate pairs of the acetic acid reaction."""

from _f2_14 import CODE, proton, w
from bhb.figlib import figure


@figure("f2-14-conjugate-pairs", size=(w(0.95), 2.3),
        alt="The reaction acetic acid plus water gives hydronium ion plus acetate ion, written across the middle."
            " Below it, two linking brackets mark the conjugate pairs. One bracket joins acetic acid on the left to"
            " the acetate ion on the right, labelled acid and conjugate base, tied by the loss of a proton. A second"
            " bracket joins water on the left to the hydronium ion on the right, labelled base and conjugate acid,"
            " tied by the gain of a proton. A small circle marked H plus sits on each bracket to show the proton that"
            " moves.")
def conjugate_pairs(c):
    xs = (0, 1.25, 2.75, 4.1)
    for x, term, role, color in zip(xs, (r"\mathrm{CH_3COOH}", r"\mathrm{H_2O}", r"\mathrm{H_3O^+}", r"\mathrm{CH_3COO^-}"),
                                    ("acid", "base", "conjugate acid", "conjugate base"), ("accent", "ink", "ink", "accent")):
        c.label((x, 0), term, size="normalsize", pos="center")
        c.text((x, -0.16), role, pos="below", color=color)
    c.label((0.7, 0), "+", size="normalsize", pos="center")
    c.label((3.38, 0), "+", size="normalsize", pos="center")
    c.label((1.98, 0), r"\rightleftharpoons", size="normalsize", pos="center")
    for a, b, y, color, words in ((1, 2, -0.72, "ink", "gains a proton"), (0, 3, -1.3, "accent", "loses a proton")):
        c.path([(xs[a], -0.42), (xs[a], y), (xs[b], y), (xs[b], -0.42)], color=color, width=1.3, arrow="->")
        proton(c, 2.0, y)
        c.text((2.0, y - 0.16), words, pos="below", color=color)

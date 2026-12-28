"""G1, Chapter 16, fig:two-arms. The two arms of eugenics: positive eugenics tries to add births among those it
favours, negative eugenics tries to prevent births among those it rejects. Both rest on the same false assumption.
"""

from _g1_16 import CODE, person, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-16-two-arms", size=(w(0.85), 2.8), aspect="equal",
        alt="A horizontal band of small plain figures stands for a population. Three figures on the left are"
            " shaded grey; above them an arrow points up, labelled positive eugenics, with the words encourage"
            " births. Three figures on the right are shaded red; below them an arrow points down, labelled"
            " negative eugenics, with the words prevent births (by sterilisation). A note reads: both assume the"
            " trait is inherited and worth changing by breeding.")
def two_arms(c):
    # the population band; the two groups that the arms pick out are shaded
    for i in range(9):
        fill = tint("ink", 0.6) if i < 3 else tint("accent", 0.45) if i > 5 else "white"
        person(c, 0.4 + i * 1.0, 3.0, s=0.34, fill=fill)

    # positive eugenics: an arrow up over the left group, encourage births
    c.arrow((1.4, 3.65), (1.4, 4.75), color="ink", width=1.2)
    c.text((1.7, 4.45), "positive eugenics", pos="right", size="footnotesize")
    c.text((1.7, 4.0), "encourage births", pos="right", size="footnotesize", color="mutedtext")

    # negative eugenics: an arrow down under the right group, prevent births
    c.arrow((7.4, 2.5), (7.4, 1.4), color="accent", width=1.2)
    c.text((7.1, 2.15), "negative eugenics", pos="left", size="footnotesize", color="accent")
    c.text((7.1, 1.7), "prevent births (by sterilisation)", pos="left", size="footnotesize", color="mutedtext")

    c.text((4.4, 0.7), "both assume the trait is inherited and worth changing by breeding", pos="center",
           size="footnotesize")

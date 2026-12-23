"""G1, Chapter 16, fig:two-arms. The two arms of eugenics: positive eugenics tries to add births among those it
favours, negative eugenics tries to prevent births among those it rejects. Both rest on the same false assumption.
"""

from _g1_16 import CODE, person, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-16-two-arms", size=(w(0.85), 2.8), aspect="equal",
        alt="A horizontal band of small plain figures stands for a population. From above, an upward arrow labelled"
            " positive eugenics points to a group of figures on the left, with the words encourage births. From below,"
            " a downward arrow labelled negative eugenics points to a group of figures on the right, with the words"
            " prevent births, and a smaller label, by sterilisation. A note reads: both assume the trait is inherited"
            " and worth changing by breeding.")
def two_arms(c):
    # the population band
    for i in range(9):
        person(c, 0.7 + i * 0.72, 3.0, s=0.22, fill="white")

    # positive eugenics: an upward arrow over the left group, encourage births
    c.arrow((1.4, 3.7), (1.4, 4.5), color="ink", width=1.0)
    c.text((1.4, 4.65), "positive eugenics", pos="above", size="footnotesize")
    c.text((1.4, 2.3), "encourage births", pos="below", size="footnotesize", color="mutedtext")

    # negative eugenics: a downward arrow under the right group, prevent births
    c.arrow((5.7, 2.3), (5.7, 1.5), color="accent", width=1.0)
    c.text((5.7, 1.35), "negative eugenics", pos="below", size="footnotesize", color="accent")
    c.text((5.7, 3.7), "prevent births", pos="above", size="footnotesize", color="mutedtext")
    c.text((5.7, 4.1), "(by sterilisation)", pos="above", size="footnotesize", color="mutedtext")

    c.text((3.7, 0.5), "both assume the trait is inherited and worth changing by breeding", pos="center",
           size="footnotesize")

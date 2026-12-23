"""F2, Chapter 15, fig:the-pair. One partner mops up added acid, the other mops up added base."""

from _f2_15 import CODE, w  # noqa: F401
from bhb.figlib import figure

PANELS = 2

HA = [(1.1, 1.1), (2.4, 0.9), (3.3, 1.4), (1.8, 1.7), (3.0, 2.0)]
A_MINUS = [(1.5, 1.0), (2.7, 1.3), (1.2, 1.9), (3.4, 0.9), (2.1, 2.1)]


def _solution(c, tag):
    c.rounded_rect(0.7, 0.5, 3.8, 2.5, 0.12, color="ink", width=0.9, fill="light")
    for p in HA:
        c.point(p, color="muted", r=2.4)
    for p in A_MINUS:
        c.point(p, color="accent", r=2.4)
    c.text((1.3, 2.3), "HA", pos="center", size="scriptsize", color="mutedtext")
    c.label((3.1, 2.25), r"\mathrm{A^-}", pos="center", size="scriptsize", color="accent")


@figure("f2-15-the-pair", size=(w(0.9), 2.9), aspect="auto", panels=2, share=False,
        alt="Two panels. In the left panel, labelled an added acid, a drop of hydrogen ions falls into a solution"
            " full of two kinds of particle, the weak acid HA and the conjugate base A minus. An arrow shows a"
            " conjugate base A minus catching a hydrogen ion and becoming HA. A note reads the base mops up the acid."
            " In the right panel, labelled an added base, a drop of hydroxide ions falls in, and an arrow shows a weak"
            " acid HA giving a hydrogen ion to a hydroxide to make water, becoming A minus. A note reads the acid mops"
            " up the base.")
def the_pair(c1, c2):
    # left: an added acid
    _solution(c1, "acid")
    c1.point((2.25, 3.3), color="ink", r=2.6)
    c1.label((2.25, 3.3), r"\mathrm{H^+}", pos="right", size="scriptsize", color="ink")
    c1.arrow((2.25, 3.05), (2.4, 1.45), color="ink", width=0.8)
    c1.label((2.6, 1.3), r"\mathrm{A^-}{+}\mathrm{H^+} \rightarrow \mathrm{HA}", pos="right", size="scriptsize",
             color="ink")
    c1.text((2.25, 3.55), "an added acid", pos="above", size="footnotesize", color="ink")
    c1.text((2.25, 0.25), "the base mops up the acid", pos="below", size="footnotesize", color="mutedtext")
    # right: an added base
    _solution(c2, "base")
    c2.label((2.25, 3.3), r"\mathrm{OH^-}", pos="right", size="scriptsize", color="ink")
    c2.point((2.05, 3.3), color="ink", r=2.6)
    c2.arrow((2.05, 3.05), (2.0, 1.55), color="ink", width=0.8)
    c2.label((2.3, 1.3), r"\mathrm{HA}{+}\mathrm{OH^-} \rightarrow \mathrm{A^-}{+}\mathrm{H_2O}", pos="right",
             size="scriptsize", color="ink")
    c2.text((2.25, 3.55), "an added base", pos="above", size="footnotesize", color="ink")
    c2.text((2.25, 0.25), "the acid mops up the base", pos="below", size="footnotesize", color="mutedtext")

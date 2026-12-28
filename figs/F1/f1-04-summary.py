"""F1, Chapter 4, fig:summary. The chapter in one picture. A benchmark is a value with its organism, condition and
source. Hold it, and you can check a claim against it or chain it into an estimate.
"""

from _f1_04 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-04-summary", size=(w(0.75), 3.0), aspect="auto",
        alt="The chapter in one picture. On the left, a benchmark card with its four parts labelled: the value one"
            " cubic micrometre, the organism Escherichia coli, the condition growing, and the source. On the right,"
            " two arrows leaving the card. The first arrow, labelled check, points to a claim being tested against the"
            " benchmark. The second arrow, labelled estimate, points to a chain of benchmarks multiplied together."
            " Below, a short reminder that a benchmark is good to about a factor of two and moves with its condition.")
def summary(c):
    c.rounded_rect(0.2, 1.5, 3.6, 4.3, 0.25, color="muted", width=1.0, fill=tint("ink", 0.98))
    c.text((1.9, 4.0), "a benchmark", pos="center", size="footnotesize")
    c.label((0.5, 3.4), r"1\ \mu\mathrm{m}^3", pos="right", size="small", color="ink")
    c.text((0.5, 2.85), "E. coli", pos="right", size="footnotesize", color="mutedtext")
    c.text((0.5, 2.4), "growing", pos="right", size="footnotesize", color="mutedtext")
    c.text((0.5, 1.95), "with a source", pos="right", size="footnotesize", color="mutedtext")

    c.arrow((3.7, 3.4), (5.2, 4.0), color="muted", width=0.8)
    c.text((4.3, 3.95), "check", pos="above", size="footnotesize", color="accent")
    c.rounded_rect(5.3, 3.5, 8.9, 4.5, 0.2, color="muted", width=0.9, fill="white")
    c.text((7.1, 4.0), "catch a claim", pos="center", size="footnotesize")

    c.arrow((3.7, 2.4), (5.2, 1.5), color="muted", width=0.8)
    c.text((4.25, 1.45), "estimate", pos="below", size="footnotesize", color="accent")
    c.rounded_rect(5.3, 0.9, 8.9, 1.9, 0.2, color="muted", width=0.9, fill="white")
    c.text((7.1, 1.4), "chain an estimate", pos="center", size="footnotesize")

    c.text((4.5, 0.3), "good to a factor of two, and it moves with its condition",
           pos="center", size="footnotesize", color="mutedtext")

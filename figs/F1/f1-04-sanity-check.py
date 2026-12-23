"""F1, Chapter 4, fig:sanity-check. A wrong claim caught with two benchmarks. On an axis of powers of ten, the true
rate of protein building, from three million proteins in twenty minutes, sits more than two rungs below the claimed
rate of a million a second. The gap is the error [milo2015].
"""

from _f1_04 import CODE, ladder_x, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 1e2, 1e7
X0, X1 = 0.8, 9.2
DECADES = [(1e2, r"10^{2}"), (1e3, r"10^{3}"), (1e4, r"10^{4}"),
           (1e5, r"10^{5}"), (1e6, r"10^{6}"), (1e7, r"10^{7}")]
TRUE, CLAIM = 2500.0, 1e6


@figure("f1-04-sanity-check", size=(w(0.85), 2.4), aspect="auto",
        alt="A horizontal axis of proteins made each second, marked in powers of ten from one hundred to ten million."
            " A dot at about two thousand five hundred is labelled the true rate, worked out from the benchmarks:"
            " three million proteins built in twenty minutes. A dot at one million is labelled the claim. A bracket"
            " between the two dots spans about two and a half powers of ten and is labelled a factor of four hundred."
            " The claim sits far to the right of the true rate, so the benchmark catches it at once.")
def sanity_check(c):
    def X(v):
        return ladder_x(v, LO, HI, X0, X1)

    yb = 1.0
    c.segment((X0, yb), (X1, yb), color="ink", width=1.0)
    for v, name in DECADES:
        x = X(v)
        c.tick((x, yb), (0, -1), length=2.2)
        c.label((x, yb - 0.35), name, pos="below", size="footnotesize", color="mutedtext")

    xt, xc = X(TRUE), X(CLAIM)
    c.point((xt, yb), color="ink", r=2.4)
    c.point((xc, yb), color="accent", r=2.4)
    c.text((xt, yb + 0.3), "true rate", pos="above", size="footnotesize")
    c.label((xt, yb + 0.72), r"2500\,/\mathrm{s}", pos="above", size="footnotesize", color="mutedtext")
    c.text((xc, yb + 0.3), "the claim", pos="above", size="footnotesize", color="accent")
    c.label((xc, yb + 0.72), r"10^{6}\,/\mathrm{s}", pos="above", size="footnotesize", color="mutedtext")
    c.brace((xt, yb + 1.3), (xc, yb + 1.3), "a factor of 400", color="muted", math=False, size="footnotesize")

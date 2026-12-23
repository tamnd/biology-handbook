"""F2, Chapter 16, fig:summary. The chapter in one picture: electrons lost and gained, the two agents, and the iron
of life."""

from _f2_16 import CODE, electron, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-16-summary", size=(w(0.95), 2.7), aspect="auto",
        alt="Three columns that sum up the chapter. The first column shows an atom losing an electron, labelled"
            " oxidation, lose electrons, and the reducing agent does this. The second column shows an atom gaining an"
            " electron, labelled reduction, gain electrons, and the oxidising agent does this. The third column shows a"
            " small haem ring with iron at its centre, labelled iron in life cycles between iron two and iron three. A"
            " line below reads a redox reaction moves electrons, the series says which way they go, and life runs on"
            " the flow.")
def summary(c):
    # column 1: oxidation
    c.circle((1.5, 2.3), 0.4, color="ink", width=1.1, fill="light")
    c.arrow((1.9, 2.4), (2.7, 2.5), color="accent", width=1.1)
    electron(c, 2.8, 2.5)
    c.text((1.5, 1.6), "oxidation", pos="center", size="footnotesize", color="accent")
    c.text((1.5, 1.25), "lose electrons", pos="center", size="footnotesize", color="ink")
    c.text((1.5, 0.9), "(reducing agent)", pos="center", size="footnotesize", color="mutedtext")

    # column 2: reduction
    c.circle((5.0, 2.3), 0.4, color="ink", width=1.1, fill="light")
    electron(c, 3.8, 2.5)
    c.arrow((3.9, 2.5), (4.6, 2.4), color="accent", width=1.1)
    c.text((5.0, 1.6), "reduction", pos="center", size="footnotesize", color="accent")
    c.text((5.0, 1.25), "gain electrons", pos="center", size="footnotesize", color="ink")
    c.text((5.0, 0.9), "(oxidising agent)", pos="center", size="footnotesize", color="mutedtext")

    # column 3: iron of life
    cx, cy = 8.0, 2.3
    c.polygon([(cx - 0.45, cy), (cx, cy + 0.45), (cx + 0.45, cy), (cx, cy - 0.45)], color="ink", width=1.0)
    c.circle((cx, cy), 0.14, color="accent", width=1.0, fill="accent")
    c.text((cx, 1.6), "iron in life", pos="center", size="footnotesize", color="accent")
    c.text((cx, 1.25), r"\mathrm{Fe^{2+}} \rightleftharpoons \mathrm{Fe^{3+}}", pos="center", size="footnotesize",
           math=True)

    c.text((4.7, 0.35), "a redox reaction moves electrons; the series says which way; life runs on the flow",
           pos="center", size="footnotesize", color="mutedtext")

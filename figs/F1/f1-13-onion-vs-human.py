"""F1, Chapter 13, fig:onion-vs-human. A human and an onion on two measures. On DNA the onion carries about five

times more; on gene count the two are close. The extra DNA in the onion is not extra genes, which is the whole of
the onion test. Genome sizes from Gregory [gregory2005]; gene counts from Ensembl [ensembl2024].
"""

from _f1_13 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-13-onion-vs-human", size=(w(0.85), 2.3), aspect="auto",
        alt="A chart with two measures for a human and for an onion, side by side. On the left, two bars for"
            " the amount of DNA: the human bar at about 3.2 billion base pairs and the onion bar about five"
            " times longer at about 16 billion. On the right, two bars for the gene count: the human at about"
            " 20000 and the onion at about 27000, close to each other. The picture shows that the onion has"
            " about five times more DNA than a human but only a similar number of genes, so the extra DNA is not"
            " extra genes.")
def onion_vs_human(c):
    # Left panel: DNA amount, bars grow upward.
    def panel(bx, title, hvalue, ovalue, hmax, hlabel, olabel, unit_top):
        yb, yt = 8, 56
        wbar = 5
        gap = 9
        hx = bx
        ox = bx + gap

        def Y(v):
            return yb + (yt - yb) * (v / hmax)

        c.segment((bx - 4, yb), (ox + wbar + 4, yb), color="ink", width=1.0)
        c.rounded_rect(hx - wbar / 2, yb, hx + wbar / 2, Y(hvalue), 0.5, color="ink", width=1.0, fill="white")
        c.rounded_rect(ox - wbar / 2, yb, ox + wbar / 2, Y(ovalue), 0.5, color="ink", width=1.0, fill="ink")
        c.text((hx, yb - 3), "human", pos="below", size="footnotesize")
        c.text((ox, yb - 3), "onion", pos="below", size="footnotesize")
        c.text((hx, Y(hvalue) + 1.5), hlabel, pos="above", size="footnotesize", color="mutedtext")
        c.text((ox, Y(ovalue) + 1.5), olabel, pos="above", size="footnotesize", color="mutedtext")
        c.text(((hx + ox) / 2, yt + 6), title, pos="above", size="footnotesize")

    panel(18, "DNA", 3.2, 16.0, 18.0, "3.2 bn bp", "16 bn bp", "")
    panel(58, "gene count", 20000.0, 27000.0, 32000.0, "20000", "27000", "")

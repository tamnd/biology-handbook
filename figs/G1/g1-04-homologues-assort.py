"""G1, Chapter 4, fig:homologues-assort. Two pairs of homologues at the first meiotic division line up in two equally
likely ways. The maternal chromosomes are drawn in ink, the paternal ones in the accent. The two ways give four kinds
of gamete in equal numbers: this is Mendel's independent assortment seen in the chromosomes.
"""

from _g1_04 import CODE, chromo, w  # noqa: F401
from bhb.figlib import figure


def arrangement(c, cx, top_long, top_short, title):
    """One metaphase cell at (cx, 5.1) and the two gametes it makes below. top_long and top_short are the colours of
    the long and short chromosome drawn above the plate; their homologues go below."""
    cy = 5.1
    c.circle((cx, cy), 1.25, color="muted", width=1.0)
    c.segment((cx - 1.15, cy), (cx + 1.15, cy), color="muted", width=0.8, dash="dashed")
    bot_long = "accent" if top_long == "ink" else "ink"
    bot_short = "accent" if top_short == "ink" else "ink"
    chromo(c, cx - 0.5, cy + 0.6, length=0.8, colour=top_long)
    chromo(c, cx + 0.5, cy + 0.55, length=0.5, colour=top_short)
    chromo(c, cx - 0.5, cy - 0.6, length=0.8, colour=bot_long)
    chromo(c, cx + 0.5, cy - 0.55, length=0.5, colour=bot_short)
    c.text((cx, cy + 1.55), title, pos="above", size="footnotesize")
    # two gametes below
    c.arrow((cx - 0.6, cy - 1.35), (cx - 0.9, cy - 2.1), color="muted", width=0.9)
    c.arrow((cx + 0.6, cy - 1.35), (cx + 0.9, cy - 2.1), color="muted", width=0.9)
    gamete(c, cx - 1.05, cy - 2.75, top_long, top_short)
    gamete(c, cx + 1.05, cy - 2.75, bot_long, bot_short)


def gamete(c, gx, gy, c_long, c_short):
    c.circle((gx, gy), 0.72, color="muted", width=0.9)
    chromo(c, gx - 0.22, gy, length=0.62, half_width=0.07, colour=c_long)
    chromo(c, gx + 0.22, gy, length=0.4, half_width=0.07, colour=c_short)


@figure("g1-04-homologues-assort", size=(w(0.98), 3.6), aspect="equal",
        alt="Two round cells side by side, each at the first division of meiosis, with a dashed line across the"
            " middle for the plate. The left cell, arrangement one, has the long and the short maternal chromosome"
            " (ink) above the line and both paternal chromosomes (accent) below. The right cell, arrangement two,"
            " has the long maternal above with the short paternal above, and the long paternal below with the short"
            " maternal below. Arrows lead from each cell to the two gametes it makes, drawn as small circles each"
            " holding one long and one short chromosome. The left cell gives an all-ink gamete and an all-accent"
            " gamete; the right cell gives two mixed gametes. A brace joins the four gametes under the label four"
            " kinds of gamete in equal numbers.")
def homologues_assort(c):
    arrangement(c, 2.5, "ink", "ink", "arrangement 1")
    arrangement(c, 7.5, "ink", "accent", "arrangement 2")
    c.brace((8.9, 1.2), (1.1, 1.2), "four kinds of gamete in equal numbers", math=False)

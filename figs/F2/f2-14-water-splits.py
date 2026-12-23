"""F2, Chapter 14, fig:water-splits. The self-ionisation of water: one molecule gives a proton to another."""

from _f2_14 import CODE, proton, water, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-14-water-splits", size=(w(0.8), 2.7), aspect="auto",
        alt="Two water molecules side by side, each drawn as an oxygen with two hydrogens. A curved arrow carries one"
            " hydrogen, marked as a proton H plus, from the first molecule to the second. The products are drawn to"
            " the right of a double arrow: a hydronium ion, H3O plus, which is the second molecule with three"
            " hydrogens, and a hydroxide ion, OH minus, which is the first molecule with one hydrogen left. A note"
            " reads at any moment only about one water molecule in 560 million is split.")
def water_splits(c):
    y = 1.9
    water(c, 0.9, y, s=0.9, label=r"\mathrm{H_2O}")
    water(c, 2.4, y, s=0.9, label=r"\mathrm{H_2O}")
    proton(c, 1.65, y + 0.62)
    c.arrow((1.15, y + 0.5), (2.15, y + 0.5), color="accent", width=0.8)
    c.label((3.5, y), r"\rightleftharpoons", pos="center", size="normalsize", color="ink")
    water(c, 4.6, y, s=0.9, hydronium=True, label=r"\mathrm{H_3O^+}")
    # hydroxide: an O with one H
    ox, oy = 6.1, y
    c.circle((ox, oy), 0.23, color="ink", width=0.9, fill="light")
    c.text((ox, oy), "O", pos="center", size="footnotesize", color="ink")
    c.path([(ox, oy), (ox + 0.3, oy + 0.23)], color="ink", width=0.7)
    c.circle((ox + 0.3, oy + 0.23), 0.11, color="ink", width=0.7, fill="white")
    c.text((ox + 0.3, oy + 0.23), "H", pos="center", size="scriptsize", color="ink")
    c.label((ox, oy - 0.56), r"\mathrm{OH^-}", pos="center", size="footnotesize", color="ink")
    c.text((3.3, 0.5), "only about one water molecule in 560 million is split",
           pos="center", size="footnotesize", color="mutedtext")

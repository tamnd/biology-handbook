"""F2, Chapter 13, fig:blood-buffer. The lungs set the acidity of the blood by how much carbon dioxide they remove."""

from _f2_13 import CODE, w  # noqa: F401
from bhb.figlib import figure

CHAIN_A = r"\mathrm{CO_2}{+}\mathrm{H_2O} \rightleftharpoons \mathrm{H_2CO_3}"
CHAIN_B = r"\rightleftharpoons \mathrm{H^+}{+}\mathrm{HCO_3^-}"


@figure("f2-13-blood-buffer", size=(w(0.95), 2.9), aspect="auto", panels=2,
        alt="Two panels joined by a blood vessel. In the left panel, labelled in the tissues, a muscle pours carbon"
            " dioxide into the blood; the chain carbon dioxide plus water to carbonic acid to hydrogen ion plus"
            " hydrogencarbonate is drawn with a large right-pointing arrow and a note more hydrogen ions, more"
            " acidic. In the right panel, labelled in the lungs, carbon dioxide leaves the blood into a breath of"
            " air; the same chain is drawn with a large left-pointing arrow and a note fewer hydrogen ions, less"
            " acidic. A label reads the lungs set the acidity by how much carbon dioxide they remove.")
def blood_buffer(c1, c2):
    # left: in the tissues
    c1.rounded_rect(0.4, 1.9, 1.5, 2.9, 0.1, color="ink", width=0.9, fill="light")
    c1.text((0.95, 2.4), "muscle", pos="center", size="footnotesize", color="ink")
    c1.arrow((1.55, 2.2), (2.3, 1.95), color="accent", width=0.9)
    c1.text((2.0, 2.4), "CO2 in", pos="above", size="footnotesize", color="accent")
    c1.label((2.3, 1.35), CHAIN_A, pos="right", size="scriptsize", color="ink")
    c1.label((2.3, 1.0), CHAIN_B, pos="right", size="scriptsize", color="ink")
    c1.arrow((1.7, 0.55), (3.3, 0.55), color="ink", width=1.4)
    c1.text((2.5, 3.5), "in the tissues", pos="above", size="footnotesize", color="ink")
    c1.text((2.5, 0.3), "more H+, more acidic", pos="below", size="footnotesize", color="mutedtext")
    # right: in the lungs
    c2.circle((1.0, 2.4), 0.5, color="ink", width=0.9, fill="light")
    c2.text((1.0, 2.4), "lung", pos="center", size="footnotesize", color="ink")
    c2.arrow((1.6, 2.6), (2.4, 2.9), color="accent", width=0.9)
    c2.text((2.1, 3.05), "CO2 out", pos="above", size="footnotesize", color="accent")
    c2.label((2.3, 1.35), CHAIN_A, pos="right", size="scriptsize", color="ink")
    c2.label((2.3, 1.0), CHAIN_B, pos="right", size="scriptsize", color="ink")
    c2.arrow((3.3, 0.55), (1.7, 0.55), color="ink", width=1.4)
    c2.text((2.5, 3.5), "in the lungs", pos="above", size="footnotesize", color="ink")
    c2.text((2.5, 0.3), "fewer H+, less acidic", pos="below", size="footnotesize", color="mutedtext")

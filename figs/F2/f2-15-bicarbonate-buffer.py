"""F2, Chapter 15, fig:bicarbonate-buffer. The twenty to one pair of blood, and how the lungs move it."""

from _f2_15 import CODE, ph_gauge, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-15-bicarbonate-buffer", size=(w(0.95), 2.9), aspect="auto", panels=2, share=False,
        alt="Two panels. The left panel shows the bicarbonate pair in blood: a box with the base hydrogencarbonate at"
            " 24 units stacked tall and the acid dissolved carbon dioxide at 1.2 units stacked short, a ratio of 20"
            " to 1, and below it the sum pH equals 6.1 plus the log of 20, which is 7.40. The right panel shows a pH"
            " dial reading 7.4 in the middle. An upward arrow marked fast breathing, less carbon dioxide points to a"
            " higher pH; a downward arrow marked slow breathing, more carbon dioxide points to a lower pH. A note"
            " reads the lungs set the acid partner.")
def bicarbonate_buffer(c1, c2):
    # left: the 20 to 1 pair
    base_y = 0.9
    scale = 2.0 / 24
    c1.region([(1.0, base_y), (1.7, base_y), (1.7, base_y + 24 * scale), (1.0, base_y + 24 * scale)],
              color="accent", k=0.35, edge="ink", width=0.9)
    c1.label((1.35, base_y + 24 * scale), r"\mathrm{HCO_3^-}", pos="above", size="scriptsize", color="ink")
    c1.text((1.35, base_y + 12 * scale), "24", pos="center", size="footnotesize", color="ink")
    c1.region([(2.6, base_y), (3.3, base_y), (3.3, base_y + 1.2 * scale), (2.6, base_y + 1.2 * scale)],
              color="muted", k=0.5, edge="ink", width=0.9)
    c1.label((2.95, base_y + 1.2 * scale + 0.08), r"\mathrm{CO_2}", pos="above", size="scriptsize", color="ink")
    c1.text((2.95, base_y - 0.02), "1.2", pos="below", size="footnotesize", color="ink")
    c1.text((2.15, base_y - 0.45), "a ratio of 20 to 1", pos="center", size="footnotesize", color="mutedtext")
    c1.label((2.15, 3.3), r"\mathrm{pH}=6.1+\log_{10}20=7.40", pos="center", size="footnotesize", color="ink")
    # right: the lungs move the pH
    yof = ph_gauge(c2, 2.1, 0.8, 3.0, 7.4, lo=6.8, hi=8.0)
    c2.text((2.1, 3.3), "the lungs set the acid partner", pos="center", size="footnotesize", color="ink")
    c2.arrow((2.55, yof(7.4)), (2.55, yof(7.9)), color="accent", width=0.9)
    c2.text((2.75, yof(7.75)), "fast breathing, less CO2", pos="right", size="scriptsize", color="mutedtext")
    c2.arrow((2.55, yof(7.4)), (2.55, yof(6.9)), color="ink", width=0.9)
    c2.text((2.75, yof(7.05)), "slow breathing, more CO2", pos="right", size="scriptsize", color="mutedtext")

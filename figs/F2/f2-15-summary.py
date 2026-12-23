"""F2, Chapter 15, fig:summary. The chapter in one picture: the pair, the equation, the open buffer of blood."""

from _f2_15 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-15-summary", size=(w(0.95), 2.6), aspect="auto", panels=3, share=False,
        alt="Three panels. The left panel, the pair, shows a weak acid HA and a conjugate base A minus, with an added"
            " acid caught by A minus and an added base caught by HA. The middle panel, the equation, shows a pH scale"
            " with pKa marked in the middle and the line pH equals pKa plus log of the ratio of base to acid. The"
            " right panel, the open buffer, shows a blood vessel between a lung and a kidney, with the lung setting"
            " the carbon dioxide and the kidney setting the hydrogencarbonate, holding pH 7.4.")
def summary(c1, c2, c3):
    # panel 1: the pair
    c1.label((1.2, 2.2), r"\mathrm{HA}", pos="center", size="normalsize", color="muted")
    c1.label((2.8, 2.2), r"\mathrm{A^-}", pos="center", size="normalsize", color="accent")
    c1.arrow((2.0, 2.2), (1.5, 2.2), color="ink", width=0.9, both=True)
    c1.arrow((0.5, 1.2), (2.55, 2.0), color="ink", width=0.8)
    c1.text((0.5, 1.1), "added acid", pos="below", size="scriptsize", color="mutedtext")
    c1.arrow((3.5, 1.2), (1.45, 2.0), color="ink", width=0.8)
    c1.text((3.5, 1.1), "added base", pos="below", size="scriptsize", color="mutedtext")
    c1.text((2.0, 3.0), "the pair", pos="above", size="footnotesize", color="ink")
    # panel 2: the equation
    c2.path([(1.0, 0.7), (1.0, 3.0)], color="ink", width=1.0, arrow="->")
    c2.path([(0.9, 1.85), (1.1, 1.85)], color="ink", width=0.8)
    c2.label((0.85, 1.85), r"\mathrm{p}K_\mathrm{a}", pos="left", size="scriptsize", color="accent")
    c2.label((1.0, 3.0), r"\mathrm{pH}", pos="above", size="scriptsize", color="ink")
    c2.label((2.6, 1.85), r"\mathrm{pH}=\mathrm{p}K_\mathrm{a}+\log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}",
             pos="right", size="scriptsize", color="ink")
    c2.text((2.3, 3.0), "the equation", pos="above", size="footnotesize", color="ink")
    # panel 3: the open buffer
    c3.circle((0.9, 1.6), 0.42, color="ink", width=0.9, fill="light")
    c3.text((0.9, 1.6), "lung", pos="center", size="scriptsize", color="ink")
    c3.rounded_rect(1.5, 1.35, 3.0, 1.85, 0.1, color="accent", width=1.0, fill="accent")
    c3.text((2.25, 1.6), "pH 7.4", pos="center", size="scriptsize", color="ink")
    c3.polygon([(3.5, 1.3), (3.9, 1.5), (3.9, 1.9), (3.5, 1.7)], color="ink", width=0.9, fill="light")
    c3.text((3.7, 1.6), "kidney", pos="center", size="scriptsize", color="ink")
    c3.text((0.9, 0.95), "sets CO2", pos="below", size="scriptsize", color="mutedtext")
    c3.text((3.7, 0.95), "sets HCO3-", pos="below", size="scriptsize", color="mutedtext")
    c3.text((2.3, 3.0), "the open buffer", pos="above", size="footnotesize", color="ink")

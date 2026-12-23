"""F3, Chapter 6, fig:charge-ladder. Glycine climbs from cation to zwitterion to anion as the pH rises."""

from _f3_06 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Glycine drawn in three charge states along a rising pH, left to right. On the acidic left is the cation,"
       " written plus H3N joined through CH2 to COOH, with net charge plus one. A reversible arrow marked pKa 2.34"
       " leads to the middle state, the zwitterion, plus H3N joined through CH2 to COO minus, with net charge zero."
       " A second reversible arrow marked pKa 9.60 leads to the anion on the right, H2N joined through CH2 to COO"
       " minus, with net charge minus one. A pH ruler below marks pKa 2.34, the isoelectric point pI near 5.97 where"
       " the net charge is zero, and pKa 9.60.")

STATES = [
    (1.9, r"\mathrm{^+H_3N{-}CH_2{-}COOH}", "+1", "ink"),
    (5.5, r"\mathrm{^+H_3N{-}CH_2{-}COO^-}", "0", "accent"),
    (9.1, r"\mathrm{H_2N{-}CH_2{-}COO^-}", "-1", "ink"),
]


def X(ph, x0=0.6, x1=10.4, lo=0, hi=14):
    return x0 + (ph - lo) / (hi - lo) * (x1 - x0)


@figure("f3-06-charge-ladder", size=(w(0.98), 2.9), aspect="auto", alt=ALT)
def charge_ladder(c):
    y = 2.3
    for x, formula, net, col in STATES:
        c.label((x, y), formula, pos="center", size="footnotesize", color=col)
        c.text((x, y - 0.42), "net " + net, pos="center", size="footnotesize", color="mutedtext")
    # the two equilibria
    for x0, x1, pka, hint in ((3.1, 4.3, "2.34", r"\pm\,\mathrm{H^+}"), (6.7, 7.9, "9.60", r"\pm\,\mathrm{H^+}")):
        c.path([(x0, y), (x1, y)], color="accent", width=0.9, arrow="<->")
        c.label(((x0 + x1) / 2, y + 0.28), r"\mathrm{p}K_\mathrm{a}\," + pka, pos="center",
                size="footnotesize", color="accent")
    # the pH ruler
    yr = 0.8
    c.path([(X(0), yr), (X(14), yr)], color="ink", width=1.0, arrow="->")
    c.label((X(14), yr), r"\mathrm{pH}", pos="right", size="footnotesize", color="ink")
    for ph in (0, 7, 14):
        c.tick((X(ph), yr), (0, 1), length=3.0)
        c.label((X(ph), yr), str(ph), pos="below", size="footnotesize", color="mutedtext", tick=True)
    for ph, name, col in ((2.34, "pKa 2.34", "mutedtext"), (5.97, "pI 5.97", "accent"), (9.60, "pKa 9.60", "mutedtext")):
        c.point((X(ph), yr), color=col, r=1.8)
        c.text((X(ph), yr + 0.3), name, pos="center", size="footnotesize", color=col)
    c.text((X(5.97), yr - 0.42), "no net charge at pI", pos="center", size="footnotesize", color="mutedtext")

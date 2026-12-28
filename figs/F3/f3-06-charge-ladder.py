"""F3, Chapter 6, fig:f3-06-charge-ladder. The three charge states of glycine along the pH."""

from _f3_06 import PKA
from _f3_kit import CODE, both, f, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-06-charge-ladder",
    size=(5.18, 2.4),
    alt="Glycine drawn in three charge states along a rising pH, left to right. On the acidic left is the"
    " cation, written plus H3N joined through CH2 to COOH, with net charge plus one. A reversible arrow"
    " marked pKa 2.34 leads to the middle state, the zwitterion, plus H3N joined through CH2 to COO minus,"
    " with net charge zero. A second reversible arrow marked pKa 9.60 leads to the anion on the right, H2N"
    " joined through CH2 to COO minus, with net charge minus one. A pH ruler below marks pKa 2.34, the"
    " isoelectric point pI near 5.97 where the net charge is zero, and pKa 9.60.")
def charge_ladder(c):
    inch(c)
    k = 0.352
    wide = 14 * k
    for x, s, words in (
        (0.62, "{}^{+}H_3N{-}CH_2{-}COOH", "net charge +1"),
        (2.52, "{}^{+}H_3N{-}CH_2{-}COO^{-}", "net charge 0"),
        (4.4, "H_2N{-}CH_2{-}COO^{-}", "net charge -1"),
    ):
        c.label((x, 0.75), r"\mathrm{" + s + "}", pos="center")
        c.text(
            (x, 0.5),
            words.replace("-1", "$-1$").replace("+1", "$+1$").replace("e 0", "e $0$"),
            pos="center",
            color="accent",
        )
    both(c, 1.34, 1.74, 0.75)
    both(c, 3.29, 3.69, 0.75)
    c.arrow((0, -0.4), (wide + 0.1, -0.4), width=1.0)
    for v in range(0, 15, 2):
        c.segment((k * v, -0.4), (k * v, -0.45), width=0.9)
        c.text((k * v, -0.47), str(v), pos="below")
    c.text((wide / 2, -0.66), "pH", pos="below")
    for v, words, y, col in (
        (2.34, f"{PKA} 2.34", -0.12, "ink"),
        (5.97, "pI 5.97", -0.12, "accent"),
        (9.6, f"{PKA} 9.60", -0.12, "ink"),
    ):
        c.segment((k * v, -0.4), (k * v, y), color=col, width=1.4)
        c.text((k * v, y + 0.02), words, pos="above", color=col)

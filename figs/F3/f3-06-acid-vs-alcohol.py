"""F3, Chapter 6, fig:acid-vs-alcohol. Acetic acid gives its proton far more freely than ethanol, because its

conjugate base spreads the charge."""

from _f3_06 import CODE, carboxylate, proton, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two columns compared. On the left, acetic acid loses a proton to become the acetate ion. The acetate ion is"
       " drawn with the negative charge spread over two oxygens, each marked delta minus, and labelled charge shared"
       " over two oxygens, stable, pKa 4.76. On the right, ethanol loses a proton to become the ethoxide ion. The"
       " ethoxide ion carries the whole negative charge on a single oxygen, and is labelled charge stuck on one"
       " oxygen, pKa 16. A note reads the more the charge spreads, the more freely the acid lets its proton go.")


@figure("f3-06-acid-vs-alcohol", size=(w(0.95), 3.2), aspect="auto", alt=ALT)
def acid_vs_alcohol(c):
    # left column: acetic acid -> acetate
    lx = 1.9
    top = (lx, 2.75)
    c.label((top[0] - 0.74, top[1] - 0.28), r"\mathrm{H_3C}", pos="left", size="scriptsize", color="ink")
    c.segment((top[0] - 0.72, top[1] - 0.28), top, color="ink", width=0.8)
    carboxylate(c, top, up=0.55, side=0.7, acid=True)
    c.text((lx, 3.15), "acetic acid", pos="center", size="footnotesize", color="ink")
    c.arrow((lx, 2.25), (lx, 1.75), color="ink", width=0.9)
    proton(c, lx + 0.5, 2.0)
    bot = (lx, 1.2)
    c.label((bot[0] - 0.74, bot[1] - 0.28), r"\mathrm{H_3C}", pos="left", size="scriptsize", color="ink")
    c.segment((bot[0] - 0.72, bot[1] - 0.28), bot, color="ink", width=0.8)
    carboxylate(c, bot, up=0.55, side=0.7, delocalised=True)
    c.text((lx, 0.55), "charge shared over two oxygens", pos="center", size="footnotesize", color="accent")
    c.text((lx, 0.3), "stable; pKa 4.76", pos="center", size="footnotesize", color="mutedtext")

    # right column: ethanol -> ethoxide
    rx = 5.8
    c.label((rx, 2.75), r"\mathrm{CH_3CH_2\!-\!O\!-\!H}", pos="center", size="small", color="ink")
    c.text((rx, 3.15), "ethanol", pos="center", size="footnotesize", color="ink")
    c.arrow((rx, 2.4), (rx, 1.75), color="ink", width=0.9)
    proton(c, rx + 1.1, 2.05)
    c.label((rx, 1.3), r"\mathrm{CH_3CH_2\!-\!O^-}", pos="center", size="small", color="ink")
    c.label((rx + 0.95, 1.3), r"-", pos="center", size="scriptsize", color="accent")
    c.text((rx, 0.55), "charge stuck on one oxygen", pos="center", size="footnotesize", color="ink")
    c.text((rx, 0.3), "barely an acid; pKa 16", pos="center", size="footnotesize", color="mutedtext")

"""F3, Chapter 6, fig:f3-06-acid-vs-alcohol. Acetate spreads its charge over two oxygens; ethoxide holds it on one."""

from _f3_06 import PKA, acetate
from _f3_kit import CODE, Mol, f, go, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-06-acid-vs-alcohol",
    size=(5.02, 2.6),
    alt="Two columns compared. On the left, acetic acid loses a proton to become the acetate ion. The acetate"
    " ion is drawn with the negative charge spread over two oxygens, each marked delta minus, and labelled"
    " charge shared over two oxygens, stable, pKa 4.76. On the right, ethanol loses a proton to become the"
    " ethoxide ion. The ethoxide ion carries the whole negative charge on a single oxygen, and is labelled"
    " charge stuck on one oxygen, pKa 16. A note reads the more the charge spreads, the more freely the"
    " acid lets its proton go.")
def acid_vs_alcohol(c):
    inch(c)
    b = 0.3
    Mol(c, (0.2, 0.55), "C1:H3C 0,0; C2 C1 0; O1:O C2 60 =; O2:OH C2 -60", b=b, width=1.2, hi="", centre="C2=O1")
    go(c, 0.95, 1.33, 0.55, under=f"$-{f('H+')}$")
    acetate(c, (1.64, 0.55), b=b)
    Mol(c, (2.87, 0.45), "C1:H3C 0,0; C2 C1 30; O:OH C2 -30", b=b, width=1.2)
    go(c, 3.7, 4.06, 0.55, under=f"$-{f('H+')}$")
    Mol(c, (4.28, 0.45), "C1:H3C 0,0; C2 C1 30; O:O- C2 -30", b=b, width=1.2, hi="O")
    for x, words in ((0.4, "acetic acid"), (1.87, "acetate"), (3.12, "ethanol"), (4.55, "ethoxide")):
        c.text((x, 0.03), words, pos="center")
    c.segment((2.47, 0.95), (2.47, -0.75), color="light", width=0.9)
    lines(c, (1.18, -0.2), "charge shared over|two oxygens: stable", pos="below", gap=0, color="accent")
    c.text((1.18, -0.68), f"{PKA} 4.76", pos="center")
    lines(c, (3.85, -0.2), "charge stuck|on one oxygen", pos="below", gap=0, color="accent")
    c.text((3.85, -0.68), f"{PKA} 16", pos="center")
    lines(
        c,
        (2.5, -0.92),
        "the more the charge spreads, the more freely|the acid lets its proton go",
        pos="below",
        gap=0,
        color="muted",
    )

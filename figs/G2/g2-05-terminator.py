"""G2, Chapter 5, fig:g2-05-terminator. The end of the message of lpp: a hairpin and a run of U. The letters are those of the genome."""

from _g2_05 import BASE, CODE, DNA1, DNA2, FIVE, PLUM, RNA, THREE, bubble, hairpin, inch, letters, lpp, pol, say, thread  # noqa: F401
from bhb.figlib import figure


def base(c, x, y, b):
    c.rounded_rect(x - 0.085, y - 0.075, x + 0.085, y + 0.075, 0.02, fill=BASE[b], color="ink", width=0.6)
    c.text((x, y), r"\smash{" + b + r"}\vphantom{H}")


@figure(
    "g2-05-terminator",
    size=(5.29, 3.0),
    alt=(
        "Panel a: lettered bases of an RNA. From the 5' end the letters AAAA lead to a stem of nine pairs, AUGGCGCAC on the left side going up and GUGCGCCAU on the right side going down, with the loop AUU on top. After "
        "the stem come seven letters U to the 3' end. Panel b, two small drawings. Above, a plum polymerase on open DNA with an orange RNA whose last part pairs with the lower strand. Below, a hairpin has formed "
        "at the back of the polymerase, the DNA is closing, and an arrow shows the RNA leaving."
    ))
def terminator(c):
    inch(c)
    s = lpp()
    i = s.index("ATGGCGCACATTGTGCGCCAT")
    rna = s[i : i + 28].replace("T", "U")
    left, loop, right, tail = rna[:9], rna[9:12], rna[12:21], rna[21:28]
    assert s[i - 4 : i] == "AAAA" and tail == "UUUUUUU"
    x, y0, st, wide = 1.0, 0.0, 0.185, 0.27
    for k in range(9):
        y = y0 + 0.1 + k * st
        c.path([(x - wide / 2, y), (x + wide / 2, y)], width=1.0)
        base(c, x - wide / 2, y, left[k])
        base(c, x + wide / 2, y, right[8 - k])
    top = y0 + 0.1 + 9 * st
    for b, (u, v) in zip(loop, ((-0.19, 0.02), (0.0, 0.14), (0.19, 0.02)), strict=True):
        base(c, x + u, top + v, b)
    for k in range(4):
        base(c, x - wide / 2 - 0.19 * (4 - k) + 0.02, y0 - 0.1, "A")
    for k in range(7):
        base(c, x + wide / 2 + 0.19 * (k + 1) - 0.02, y0 - 0.1, "U")
    c.text((x - wide / 2 - 0.19 * 4 - 0.08, y0 - 0.1), FIVE, pos="left", gap=2)
    c.text((x + wide / 2 + 0.19 * 7 + 0.08, y0 - 0.1), THREE, pos="right", gap=2)
    c.text((x + wide / 2 + 0.17, y0 + 0.1 + 4 * st), "stem", pos="right", gap=2)
    c.text((x + 0.32, top + 0.1), "loop", pos="right", gap=2)
    c.text((x + wide / 2 + 0.19 * 4, y0 - 0.33), "run of U")
    c.text((0.0, top + 0.42), "(a)~the end of the message", pos="right", gap=0)
    # the polymerase before and after the hairpin
    c.text((3.05, top + 0.42), "(b)~it slips out", pos="right", gap=0)
    for k, y in enumerate((1.5, 0.35)):
        m = 4.2
        pol(c, m, y, 1.0, wide=1.15)
        bubble(c, 3.15, m - 0.33, m + 0.33, 5.0, y, h=0.09)
        if k == 0:
            c.path([(m - 0.19, y - 0.075), (m + 0.17, y - 0.075)], color=RNA, width=2.0)
            thread(c, [(m - 0.19, y - 0.075), (m - 0.3, y - 0.16), (m - 0.52, y - 0.36), (m - 0.95, y - 0.33)], 2.0)
        else:
            f, g = hairpin(c, m - 0.66, y - 0.42, h=0.17, w=0.04, turn=8, width=2.0)
            c.path([g, (m - 0.5, y - 0.36), (m - 0.12, y - 0.1), (m + 0.17, y - 0.075)], color=RNA, width=2.0)
            thread(c, [f, f + (-0.12, -0.03), (m - 1.05, y - 0.38)], 2.0)
            c.arrow((m - 0.62, y - 0.56), (m - 1.0, y - 0.56), width=1.1)
    c.arrow((4.2, 1.1), (4.2, 0.78), width=1.1)

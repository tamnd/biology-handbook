"""G2, Chapter 5, fig:g2-05-three-polymerases. The three machines of a nucleus and the promoter of human beta-globin.

The places of the signals are those of data/G2/beta-globin (Ensembl release 116): place 1 is the first base of the message."""

from _g2_05 import BOX, CODE, DNA1, card, dna, inch, lines, pol, say, start_arrow  # noqa: F401
from bhb.figlib import figure

MADE = [("I", r"large RNAs|of the ribosome"), ("II", r"messages|for proteins"), ("III", r"transfer RNA,|5S RNA")]


@figure(
    "g2-05-three-polymerases",
    size=(5.29, 2.75),
    alt=(
        "Panel a: three plum bodies with the numbers I, II and III. Under I stands: large RNAs of the ribosome. Under II: messages for proteins. Under III: transfer RNA, 5S RNA. Panel b: a line of DNA from place -120 to place 20 with four boxes: two boxes CACCC near "
        "-103 and -88, one box CCAAT near -74, one box TATA near -29. A bent arrow at place 1 points to the right."
    ))
def three_polymerases(c):
    inch(c)
    c.text((0, 2.62), "(a)~three machines", pos="right", gap=0)
    for k, (n, words) in enumerate(MADE):
        x = 0.88 + 1.75 * k
        card(c, x - 0.82, 1.32, x + 0.82, 2.45)
        pol(c, x, 2.12, 0.66)
        c.text((x, 2.13), r"\textbf{" + n + "}")
        lines(c, (x, 1.6), words)
    c.text((0, 1.02), "(b)~the promoter of human beta-globin", pos="right", gap=0)
    u, y = 0.0315, 0.32

    def at(p):
        return 0.3 + (p + 120 - (p > 0)) * u

    dna(c, at(-120), at(22), y)
    for a, b, word in ((-105, -101, "CACCC"), (-90, -86, "CACCC"), (-76, -72, "CCAAT"), (-32, -26, "TATA")):
        c.rounded_rect(at(a) - 0.016, y - 0.09, at(b) + 0.016, y + 0.09, 0.015, fill=BOX, color=DNA1, width=0.8)
        c.text(((at(a) + at(b)) / 2, y + 0.11), word, pos="above", gap=1.5, size="footnotesize")
    start_arrow(c, at(1), y + 0.04, 0.3, 0.45)
    for p in (-100, -80, -60, -40, -20, 1):
        c.path([(at(p), y - 0.12), (at(p), y - 0.17)], width=0.7)
        c.text((at(p), y - 0.18), f"${p}$", pos="below", gap=1.5)

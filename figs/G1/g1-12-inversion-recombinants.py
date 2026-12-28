"""G1, Chapter 12, fig:inversion-recombinants. An inversion heterozygote in meiosis. The two chromosomes pair only
by looping the reversed stretch. A crossover inside the loop of a paracentric inversion makes one chromosome with
two centromeres, which breaks, and one with none, which is lost, so a cross recovers almost only parental orders.
"""

from _g1_12 import CODE, centromere, hbar, inversion_loop, tick, w  # noqa: F401
from bhb.figlib import figure


HW = 0.12


def letters(c, y, xs, chars, colour="ink"):
    for x, ch in zip(xs, chars):
        c.text((x, y + 0.1), ch, pos="above", size="footnotesize", color=colour)


@figure("g1-12-inversion-recombinants", size=(w(1), 3.4), aspect="equal",
        alt="Three stages, left to right. On the left, two chromosomes: a normal one with gene order A B C D E"
            " F, and an inverted one with the middle reversed, A D C B E F, each with a centromere dot drawn to"
            " the left of the lettered run. In the middle, the two chromosomes pair in meiosis by forming a"
            " matching loop over the reversed stretch B C D, labelled inversion loop, with a cross-over X mark"
            " on the two paired chromosomes in the loop. On the right, the two crossover products: one"
            " chromosome drawn with two centromere dots and a jagged break across it, labelled two centromeres,"
            " breaks and is lost, and one chromosome with no centromere dot, labelled no centromere, left"
            " behind. A line of text reads: only the non-crossover chromosomes reach a living offspring, so the"
            " recombinants are not recovered.")
def inversion_recombinants(c):
    # --- stage 1: the normal and the inverted chromosome
    nx = [0.85, 1.15, 1.45, 1.75, 2.05, 2.35]
    hbar(c, 0.3, 2.6, 5.6, hw=HW, fill="white")
    centromere(c, 0.52, 5.6)
    letters(c, 5.6, nx, "ABCDEF")
    hbar(c, 0.3, 2.6, 4.6, hw=HW, colour="accent", fill="white")
    centromere(c, 0.52, 4.6, colour="accent")
    letters(c, 4.6, nx, "ADCBEF", colour="accent")
    c.text((1.45, 4.1), "normal and", pos="below", size="footnotesize", color="mutedtext")
    c.text((1.45, 3.72), "inverted", pos="below", size="footnotesize", color="mutedtext")

    # --- stage 2: the inversion loop with a crossover inside
    cx, cy, r, g = 4.95, 4.5, 0.62, 0.075
    oy = inversion_loop(c, cx, cy, r, 1.6, g)
    centromere(c, cx - 1.3, cy + g)
    centromere(c, cx - 1.3, cy - g, colour="accent")
    letters(c, cy + g, [cx - 0.98], "A")
    letters(c, cy + g, [cx + 0.75, cx + 1.2], "EF")
    c.text((cx - r - 0.05, oy + 0.1), "B", pos="left", size="footnotesize")
    c.text((cx + r + 0.05, oy + 0.1), "D", pos="right", size="footnotesize")
    c.text((cx, oy + r + 0.1), "C", pos="above", size="footnotesize")
    tick(c, cx + (r - g) * 0.64, oy + (r - g) * 0.77, ok=False, s=0.13)
    c.text((cx, oy + r + 0.55), "inversion loop", pos="above", size="footnotesize")
    c.text((cx, 4.1), "crossover", pos="below", size="footnotesize", color="mutedtext")
    c.text((cx, 3.72), "inside the loop", pos="below", size="footnotesize", color="mutedtext")

    # --- stage 3: the two unbalanced products
    hbar(c, 7.2, 8.13, 5.6, hw=HW, fill="white")
    hbar(c, 8.37, 9.3, 5.6, hw=HW, fill="white")
    centromere(c, 7.45, 5.6)
    centromere(c, 9.05, 5.6)
    c.path([(8.3, 5.9), (8.18, 5.72), (8.32, 5.58), (8.18, 5.44), (8.3, 5.28)], color="accent", width=1.3)
    c.text((9.55, 5.78), "two centromeres:", pos="right", size="footnotesize")
    c.text((9.55, 5.4), "breaks and is lost", pos="right", size="footnotesize")
    hbar(c, 7.5, 9.0, 4.6, hw=HW, colour="muted", fill="white")
    c.text((9.55, 4.78), "no centromere:", pos="right", size="footnotesize")
    c.text((9.55, 4.4), "left behind", pos="right", size="footnotesize")
    c.segment((2.95, 3.4), (2.95, 6.7), color="light", width=0.8)
    c.segment((6.9, 3.4), (6.9, 6.7), color="light", width=0.8)

    c.text((5.9, 3.1), "only the non-crossover chromosomes reach a living offspring,",
           pos="below", size="footnotesize", color="mutedtext")
    c.text((5.9, 2.68), "so the recombinants are not recovered",
           pos="below", size="footnotesize", color="mutedtext")

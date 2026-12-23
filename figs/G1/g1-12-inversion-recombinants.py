"""G1, Chapter 12, fig:inversion-recombinants. An inversion heterozygote in meiosis. The two chromosomes pair only
by looping the reversed stretch. A crossover inside the loop of a paracentric inversion makes one chromosome with
two centromeres, which breaks, and one with none, which is lost, so a cross recovers almost only parental orders.
"""

from _g1_12 import CODE, centromere, hbar, w  # noqa: F401
from bhb.figlib import figure

HW = 0.1


def letters(c, y, xs, chars, colour="ink"):
    for x, ch in zip(xs, chars):
        c.text((x, y + 0.24), ch, pos="above", size="footnotesize", color=colour)


@figure("g1-12-inversion-recombinants", size=(w(1), 3.4), aspect="equal",
        alt="Three stages, left to right. On the left, two chromosomes: a normal one with gene order A B C D E F, and"
            " an inverted one with the middle reversed, A D C B E F, each with a centromere dot drawn to the left of"
            " the lettered run. In the middle, the two chromosomes pair in meiosis by forming a matching loop over"
            " the reversed stretch B C D, labelled inversion loop, with a cross-over X mark drawn inside the loop."
            " On the right, the two crossover products: one chromosome drawn with two centromere dots and a jagged"
            " break across it, labelled two centromeres, breaks and is lost, and one chromosome with no centromere"
            " dot, labelled no centromere, left behind. A line of text reads: only the non-crossover chromosomes"
            " reach a living offspring, so the recombinants are not recovered.")
def inversion_recombinants(c):
    # --- stage 1: the normal and the inverted chromosome
    nx = [0.9, 1.15, 1.4, 1.65, 1.9, 2.15]
    hbar(c, 0.55, 2.35, 5.4, hw=HW, colour="ink", fill="white")
    centromere(c, 0.72, 5.4)
    letters(c, 5.4, nx, list("ABCDEF"))
    hbar(c, 0.55, 2.35, 4.4, hw=HW, colour="ink", fill="white")
    centromere(c, 0.72, 4.4)
    letters(c, 4.4, nx, list("ADCBEF"), colour="accent")
    c.text((1.45, 3.85), "normal and inverted", pos="below", size="footnotesize", color="mutedtext")

    # --- stage 2: the inversion loop with a crossover inside
    cx, cy = 4.9, 4.9
    hbar(c, 3.4, 4.0, cy, hw=HW, colour="ink", fill="white")
    c.spline([(4.0, cy + HW), (4.3, cy + 0.9), (5.5, cy + 0.9), (5.8, cy + HW)],
             color="ink", width=1.1)
    c.spline([(4.0, cy - HW), (4.3, cy - 0.9), (5.5, cy - 0.9), (5.8, cy - HW)],
             color="accent", width=1.1)
    hbar(c, 5.8, 6.4, cy, hw=HW, colour="ink", fill="white")
    # the crossover X inside the loop
    c.segment((4.78, cy + 0.2), (5.02, cy - 0.2), color="ink", width=1.2)
    c.segment((5.02, cy + 0.2), (4.78, cy - 0.2), color="ink", width=1.2)
    c.text((cx, cy + 1.05), "inversion loop", pos="above", size="footnotesize")
    c.text((cx, 3.85), "crossover inside the loop", pos="below", size="footnotesize", color="mutedtext")

    # --- stage 3: the two unbalanced products
    px = [7.4, 7.65, 7.9, 8.15, 8.4, 8.65]
    hbar(c, 7.1, 8.85, 5.5, hw=HW, colour="ink", fill="white")
    centromere(c, 7.25, 5.5)
    centromere(c, 8.7, 5.5)
    # the jagged break
    c.path([(7.95, 5.5 + HW + 0.05), (8.05, 5.5 + 0.02), (7.95, 5.5 - 0.02), (8.05, 5.5 - HW - 0.05)],
           color="ink", width=1.2)
    c.text((9.0, 5.5), "two centromeres: breaks and is lost", pos="right", size="footnotesize")
    hbar(c, 7.1, 8.85, 4.5, hw=HW, colour="muted", fill="white")
    c.text((9.0, 4.5), "no centromere: left behind", pos="right", size="footnotesize")

    c.text((5.0, 3.15), "only the non-crossover chromosomes reach a living offspring,",
           pos="below", size="footnotesize", color="mutedtext")
    c.text((5.0, 2.8), "so the recombinants are not recovered",
           pos="below", size="footnotesize", color="mutedtext")

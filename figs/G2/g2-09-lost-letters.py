"""G2, Chapter 9, fig:g2-09-lost-letters. One lost letter shifts all codons after it, three lost letters do not."""

from _g2_09 import CODE, CODON, FIVE, THREE_LETTERS, coding, inch, letters, say
from bhb.figlib import figure

STEP, GAP = 0.177, 0.075


def codons(c, x, y, seq, new=()):
    for k in range(8):
        u = x + k * (3 * STEP + GAP)
        word = seq[3 * k : 3 * k + 3]
        letters(c, u, y, word, step=STEP)
        c.path([(u - 0.07, y - 0.045), (u + 2 * STEP + 0.07, y - 0.045)], width=1.2)
        name = THREE_LETTERS[CODON[word]]
        say(c, u + STEP, y - 0.17, r"\textbf{" + name + "}" if k in new else name)


@figure(
    "g2-09-lost-letters",
    size=(5.29, 3.35),
    alt=(
        "Three rows of eight codons from codon 5 on, each from the 5' side to the 3' side. Normal: ACT CCT GAG GAG AAG TCT GCC GTT, Thr Pro Glu Glu Lys Ser Ala Val, 147 residues. One A lost: ACT CCT GGG AGA AGT "
        "CTG CCG TTA, Thr Pro and then in bold Gly Arg Ser Leu Pro Leu, with a stop after 18 residues. GAG lost: ACT CCT GAG AAG TCT GCC GTT ACT, "
        "Thr Pro Glu Lys Ser Ala Val Thr, 146 residues."
    ))
def lost_letters(c):
    inch(c)
    s = coding()
    x = 0.32
    rows = (
        ("normal", "$147$ residues", s[12:], ()),
        ("one A lost", "stop after $18$ residues", s[12:19] + s[20:], range(2, 8)),
        ("GAG lost", "$146$ residues", s[12:21] + s[24:], ()),
    )
    for k, (words, right, seq, new) in enumerate(rows):
        y = 2.62 - 1.12 * k
        say(c, x - 0.1, y + 0.42, r"\textbf{" + words + "}", pos="right", gap=0)
        say(c, 5.2, y + 0.42, right, pos="left", gap=0)
        codons(c, x, y, seq, new)
        c.text((x - 0.09, y + 0.08), FIVE, pos="left", gap=2)
        c.text((x + 8 * (3 * STEP + GAP) - 0.16, y + 0.05), r"$\cdots$", pos="right", gap=0)
    u = x + 2 * (3 * STEP + GAP) + STEP
    c.rounded_rect(u - 0.1, 2.6, u + 0.1, 2.86, 0.02, color="ink", width=1.8)

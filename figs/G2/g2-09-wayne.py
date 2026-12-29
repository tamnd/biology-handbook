"""G2, Chapter 9, fig:g2-09-wayne. The end of the alpha chain with and without one A: haemoglobin Wayne."""

from _g2_09 import CODE, CODON, FIVE, ROOT, THREE_LETTERS, inch, letters, say
from bhb.figlib import figure

STEP, GAP = 0.146, 0.052


@figure(
    "g2-09-wayne",
    size=(5.29, 2.5),
    alt=(
        "Two rows of codons from the end of the alpha-globin message, written with T for U, from the 5' side to the 3' side. Normal: TCC AAA TAC CGT TAA, Ser Lys Tyr Arg stop, and then "
        "GCT GGA GCC TCG GTA in white boxes, which are not translated. One A lost: TCC AAT ACC GTT AAG CTG GAG CCT CGG TAG, Ser Asn Thr Val Lys Leu Glu Pro Arg stop. "
        "The two stop codons have a thick frame."
    ))
def wayne(c):
    inch(c)
    last, after = (ROOT / "beta-globin-variants" / "extract" / "hba2-end.txt").read_text(encoding="ascii").split()
    whole = last[9:] + after
    assert whole.startswith("TCCAAATACCGTTAA")
    for row, (words, seq) in enumerate((("normal", whole), ("one A lost", whole[:5] + whole[6:]))):
        y, x = 1.72 - 1.3 * row, 0.3
        say(c, x - 0.1, y + 0.45, r"\textbf{" + words + "}", pos="right", gap=0)
        c.text((x - 0.07, y + 0.08), FIVE, pos="left", gap=2)
        done = False
        for k in range(10):
            word = seq[3 * k : 3 * k + 3]
            u = x + k * (3 * STEP + GAP)
            letters(c, u, y, word, step=STEP, fill="white" if done else None, edge="muted" if done else "ink")
            if done:
                continue
            name = THREE_LETTERS[CODON[word]]
            c.path([(u - 0.06, y - 0.05), (u + 2 * STEP + 0.06, y - 0.05)], width=1.2)
            new = row == 1 and 0 < k and name != "stop"
            say(c, u + STEP, y - 0.18, r"\textbf{" + name + "}" if new else name)
            if name == "stop":
                c.rounded_rect(u - 0.09, y - 0.025, u + 2 * STEP + 0.09, y + 0.24, 0.02, color="ink", width=2.0)
                done = True
        assert done
        c.text((x + 10 * (3 * STEP + GAP) - 0.12, y + 0.05), r"$\cdots$", pos="right", gap=0)

"""F6, Chapter 4, fig:f6-04-gc-answers (04-when-a-function-cannot-answer.md). Three texts and the answers of two functions."""

from _f6_04 import LETTER, code, head, say, strand, w
from bhb.figlib import figure, tint

W, H = w(1), 2.30
GOOD, BAD = "GGGCGGCGACCT", "GGGCGGNGACCT"
Y = [1.50, 0.86, 0.22]
S = 0.195


def share(text):
    return (text.count("G") + text.count("C")) / len(text)


assert (f"{share(GOOD):.2f}", f"{share(BAD):.2f}", BAD.index("N") + 1) == ("0.83", "0.75", 7) and GOOD.count("G") + GOOD.count("C") == 10


@figure("f6-04-gc-answers", size=(W, H), aspect="equal",
        alt="A table drawn with three strips of letters. The first strip is GGGCGGCGACCT with ten letters tinted as G or C. The second strip is the same with N in place 7, with a ring around the N. The third strip is empty. Two columns "
            "stand to the right. In the column number only the answers are 0.83, 0.75 and NaN. In the column number or error they are 0.83, letter N at place 7, and the sequence is empty.")
def answers(c):
    c.view(0, W, 0, H)
    fills = {l: tint(LETTER[l], 0.70) for l in "GC"}
    head(c, 0.12 + 6 * S, 2.10, "the text")
    head(c, 3.12, 2.10, "number only")
    head(c, 4.48, 2.10, "number or error")
    for y in (1.90, 1.26, 0.62):
        c.segment((0.06, y), (W - 0.06, y), color="light" if y < 1.9 else "ink", width=0.6 if y < 1.9 else 0.9)
    strand(c, 0.14, Y[0] - S / 2 + 0.08, GOOD, S, fills)
    xs = strand(c, 0.14, Y[1] - S / 2 + 0.08, BAD, S, fills)
    c.circle((xs[6], Y[1] + 0.08), 0.143, color="ink", width=1.8)
    c.segment((0.06, Y[2] + 0.08), (0.14 + 12 * S + 0.08, Y[2] + 0.08), color="muted", width=1.0, dash="dashed")
    for y, one, two in zip(Y, ("0.83", "0.75", "NaN"), ("0.83", "letter N at place 7", "the sequence is empty")):
        code(c, 3.12, y + 0.08, one)
        if two == "0.83":
            code(c, 4.48, y + 0.08, two)
        else:
            say(c, 4.48, y + 0.08, two)

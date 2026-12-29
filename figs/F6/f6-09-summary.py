"""F6, Chapter 9, fig:f6-09-summary (summary.md). Sign, score, chance, sum, decision, and the check against the genome."""

from _f6_09 import DOUBT, FAINT, bent, cell, chance, code, cup, head, phage, rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.02
S = 0.24
SHORT = (("G", "I", 40), ("A", "I", 40), ("T", "?", 30), ("T", "5", 20), ("A", "+", 10), ("C", "$", 3))


@figure("f6-09-summary", size=(W, H), aspect="equal",
        alt="Six letters of a made-up read stand in a column, each with its sign, its score and its chance of being wrong as a red bar. An arrow leads from the bars to a cup that holds 0.61 of one wrong letter. A question asks: less than one? The answer yes leads to "
            "a read that is kept, the answer no leads to a read that is set aside. Above, the kept read is held against the genome of the virus.")
def summary(c):
    c.view(0, W, 0.28, 0.28 + H)
    top = 2.72
    for x, words in ((0.24, "letter"), (0.74, "sign"), (1.24, "score"), (1.86, "chance")):
        say(c, x, 3.08, words, color="accent" if words == "chance" else "ink")
    total = 0.0
    for k, (l, s, q) in enumerate(SHORT):
        assert ord(s) - 33 == q
        y = top - k * 0.34
        cell(c, 0.24, y, S, l)
        cell(c, 0.74, y, S, "\\" + s if s == "$" else s, fill=tint("dna", 0.86))
        code(c, 1.24, y, str(q))
        p = chance(q)
        total += p
        rect(c, 1.56, y - 0.07, 1.56 + max(1.15 * p, 0.004), y + 0.07, fill=DOUBT, color="accent", width=0.6)
    say(c, 1.10, 0.62, "add the chances,")
    say(c, 1.10, 0.42, "not the scores")
    assert round(total, 2) == 0.61
    bent(c, (2.24, 1.90), (2.44, 1.94), (2.64, 1.92), color="accent")
    cup(c, 2.98, 1.62, 0.56, 0.62, total)
    c.segment((2.70, 2.24), (3.26, 2.24), color="ink", width=0.8, dash="dashed")
    say(c, 2.98, 2.50, "less than 1?")
    say(c, 2.98, 1.42, f"{total:.2f}", color="accent")
    bent(c, (3.34, 2.10), (3.56, 2.26), (3.80, 2.34))
    say(c, 3.50, 2.42, "yes")
    bent(c, (3.34, 1.72), (3.56, 1.42), (3.80, 1.26))
    say(c, 3.46, 1.26, "no")
    for y, fill, dash in ((2.36, tint("dna", 0.80), "solid"), (1.24, "white", "dashed")):
        rect(c, 3.88, y - 0.07, 5.06, y + 0.07, fill=fill, dash=dash, width=1.0)
    say(c, 4.47, 1.98, "keep")
    say(c, 4.47, 1.00, "set aside")
    phage(c, 4.82, 3.00, 0.40, k=0.8)
    say(c, 4.62, 2.92, "check it", pos="left")

"""F6, Chapter 9, fig:f6-09-thousand-reads (07-does-the-read-fit-the-genome.md). Each of the 1,000 reads is one dot: kept or
set aside by the rule, and with its middle found in the genome or not. The same counts as in the program c09fit."""

from _f6_09 import CASE, cut_adapter, fits, genome, good, head, reads, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.27
COLS, D = 40, 0.0600
COUNTS = {}


def table(cut):
    dna = genome()
    out = {}
    for r in reads():
        short = cut_adapter(r)
        key = (good(short if cut else r), fits(short[0], dna))
        out[key] = out.get(key, 0) + 1
    return out


def block(c, x, top, yes, no, accent_no, accent_yes):
    """yes dots, then no dots, in rows of COLS from the top. Gives back the lower edge."""
    n = yes + no
    for i in range(n):
        p = (x + (i % COLS + 0.5) * D, top - (i // COLS + 0.5) * D)
        fit = i < yes
        if fit:
            c.circle(p, 0.0215, n=10, fill="accent" if accent_yes else tint("dna", 0.25), color=None)
        else:
            c.circle(p, 0.0190, n=10, fill="white", color="accent" if accent_no else "ink", width=0.5)
    return top - ((n - 1) // COLS + 1) * D


@figure("f6-09-thousand-reads", size=(W, H), aspect="equal", panels=1,
        alt="Two fields of 1,000 dots side by side, left the rule on whole reads, right the rule after the adapter is cut off. Each field has an upper part, kept, and a lower part, set aside. Filled dots are reads whose middle stands in the genome, open "
            "rings are the others. On the left the lower part is large and has many filled red dots, good reads that were lost. On the right the lower part is small, with five filled red dots.")
def thousand(c):
    c.view(0, W, 0.28, 0.28 + H)
    for k, cut in enumerate((False, True)):
        t = table(cut)
        assert sum(t.values()) == 1000
        COUNTS[cut] = t
        x = 0.10 + k * 2.69
        head(c, x + COLS * D / 2, 3.40, ("whole reads", "adapter cut first")[k])
        yes, no = t[(True, True)], t[(True, False)]
        say(c, x - 0.07, 3.16, f"kept: {yes + no}", pos="right")
        low = block(c, x, 3.04, yes, no, False, False)
        yes, no = t[(False, True)], t[(False, False)]
        y = low - 0.24
        say(c, x - 0.07, y, f"set aside: {yes + no}", pos="right")
        y = block(c, x, y - 0.15, yes, no, False, True)
        say(c, x - 0.07, y - 0.16, f"{yes} good reads lost", pos="right", color="accent")
    y = 0.44
    c.circle((0.50, y), 0.030, n=20, fill=tint("dna", 0.25), color=None)
    say(c, 0.58, y, "in the genome of the virus", pos="right")
    c.circle((3.02, y), 0.028, n=20, fill="white", color="ink", width=0.7)
    say(c, 3.10, y, "not found there", pos="right")

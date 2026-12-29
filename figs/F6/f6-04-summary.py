"""F6, Chapter 4, fig:f6-04-summary (summary.md). What goes in, what stays behind, and the two ways out."""

from _f6_04 import HOT, bent, box, code, envelope, question, say, step, strand, w
from bhb.figlib import figure, tint

W, H = w(1), 3.36
TEXT = "GGGCGGCGACCT"
S = 0.132
assert f"{(TEXT.count('G') + TEXT.count('C')) / len(TEXT):.2f}" == "0.83"


@figure("f6-04-summary", size=(W, H), aspect="equal",
        alt="One picture of the chapter. In the middle a box with the name gcFraction and a comment line above it. From the left a strip of the letters GGGCGGCGACCT goes in as a copy, and the original stays in main. On the right two ways "
            "lead out. The upper one carries 0.83 and nil. The lower one carries an error with the words letter N at place 7. Both lead to the question err != nil. From there one arrow leads to a check mark, use the number, and the other to "
            "an open envelope, read the reason.")
def summary(c):
    c.view(0, W, 0.14, 0.14 + H)
    # main keeps the original
    c.rounded_rect(0.04, 2.83, 1.86, 3.46, 0.07, fill=tint("ink", 0.95), color="muted", width=0.8)
    code(c, 0.14, 3.32, "main", pos="right")
    strand(c, 0.16, 2.96, TEXT, S)
    say(c, 1.98, 3.02, "the original stays", pos="right")
    c.arrow((0.95, 2.76), (0.95, 2.26), width=1.3)
    say(c, 1.03, 2.51, "copy", pos="right")
    strand(c, 0.16, 2.04, TEXT, S)
    c.arrow((1.88, 2.11), (2.10, 2.11), width=1.3)
    # the function
    step(c, 2.64, 2.11, 1.00, 0.46, "gcFraction")
    code(c, 2.16, 2.52, "// the share of G and C", pos="right", color="mutedtext")
    c.arrow((3.18, 2.17), (3.50, 2.25), width=1.3)
    c.arrow((3.18, 2.03), (3.50, 1.83), color="accent", width=1.6)
    box(c, 3.80, 2.25, 0.46, 0.25, "0.83")
    box(c, 4.30, 2.25, 0.40, 0.25, "nil")
    c.rounded_rect(3.54, 1.62, 4.92, 1.90, 0.05, fill=HOT, color="accent", width=1.1)
    say(c, 4.23, 1.76, "letter N at place 7")
    # the question, and the two ways on
    question(c, 4.16, 0.92, 1.14, 0.36, "err != nil")
    bent(c, (4.55, 2.25), (4.96, 2.12), (5.10, 1.70), (5.00, 1.22), (4.74, 0.98))
    c.arrow((4.16, 1.58), (4.16, 1.14), color="accent", width=1.6)
    c.arrow((3.56, 1.00), (2.86, 1.28), width=1.3)
    c.arrow((3.56, 0.84), (2.86, 0.50), color="accent", width=1.6)
    code(c, 3.24, 1.36, "false")
    code(c, 3.24, 0.44, "true", color="accent")
    c.path([(2.36, 1.32), (2.48, 1.20), (2.70, 1.48)], color="ink", width=3.4)
    say(c, 2.16, 1.32, "use the number", pos="left")
    envelope(c, 2.32, 0.24, 0.46, 0.28)
    say(c, 2.16, 0.40, "read the reason", pos="left")

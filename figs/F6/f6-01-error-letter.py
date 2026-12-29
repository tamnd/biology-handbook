"""F6, Chapter 1, fig:f6-01-error-letter (04-an-error-message-is-a-letter.md). The message as an address on an envelope."""

from _f6_01 import GLASS, SHADE, lead, say, w, yeast
from bhb.figlib import figure, tint

W, H = w(1), 2.20
CW = 5.0 / 72.27  # the width of one sign of the fixed-width letters, measured in the picture
TEXT = "./main.go:6:6:~undefined:~fmt.Printn"


@figure("f6-01-error-letter", size=(W, H), aspect="equal",
        alt="A large envelope that carries the message ./main.go:6:6: undefined: fmt.Printn like an address. Four short lines lead from the parts of the message to words. main.go is the file. The first 6 is the line. The second 6 is the "
            "sign in the line. The rest, undefined: fmt.Printn, is what the machine could not accept. In the left corner stand the words "
            "from the compiler, to you. A stamp in the right corner shows a budding yeast cell.")
def error_letter(c):
    c.view(0, W, 0, H)
    x0, x1, y0, y1 = 0.30, W - 0.30, 0.66, 2.17
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color="ink", width=1.2)
    # the stamp, with a wavy postmark
    a, b = x1 - 0.72, y1 - 0.86
    c.polygon([(a, b), (a + 0.60, b), (a + 0.60, b + 0.76), (a, b + 0.76)], fill=tint("water", 0.85), color="ink", width=0.9)
    yeast(c, a + 0.30, b + 0.28, 0.40, k=0.7)
    for k in range(4):
        y = b + 0.20 + 0.11 * k
        c.spline([(a - 0.92 + 0.115 * i, y + (0.025 if i % 2 else -0.025)) for i in range(8)], color="muted", width=0.9)
    say(c, x0 + 0.14, y1 - 0.18, "from the compiler", pos="right")
    say(c, x0 + 0.14, y1 - 0.36, "to you", pos="right")
    # the message
    left = (x0 + x1) / 2 - len(TEXT) * CW / 2
    y = y0 + 0.44
    c.rounded_rect(left - 0.10, y - 0.15, left + len(TEXT) * CW + 0.10, y + 0.15, 0.04, fill=GLASS, color=None)
    say(c, (x0 + x1) / 2, y, r"\texttt{" + TEXT + "}")
    parts = [(2, 9, "the file", 0.86), (10, 11, "the line", 1.56), (12, 13, "the sign", 2.26), (15, 36, "what the machine could not accept", 3.86)]
    for i, j, words, x in parts:
        u, v = left + i * CW, left + j * CW
        m = (u + v) / 2
        c.segment((u, y - 0.12), (v, y - 0.12), color="accent", width=1.6)
        lead(c, (m, y - 0.14), (x, 0.36))
        say(c, x, 0.20, words)

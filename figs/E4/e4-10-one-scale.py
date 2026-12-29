"""E4, Chapter 10, fig:e4-10-one-scale (03-eight-fingers.md). The fin of Eusthenopteron, the fin of Tiktaalik and the front limb of Acanthostega, all at one scale."""

from _e4_10 import CODE, DIGIT, MANY, ONE, TWO, acanthostega, eusthenopteron, fill_of, frame, say, tiktaalik, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.6
S = 0.161                       # inches for a centimetre, the same for the three
TOP = 3.36


@figure("e4-10-one-scale", size=(W, H), aspect="equal",
        alt="Three front limbs side by side at one scale, each with the shoulder at the top. Left, Eusthenopteron: a small stout humerus, a long radius and a short ulna, a few small bones and"
            " a fan of rays. Middle, Tiktaalik: a humerus nearly 8 centimetres long, a radius twice as long as the ulna, rows of small bones, and rays along the sides. Right, Acanthostega: a"
            " broad humerus with a square flange, a radius longer than the ulna, one wrist bone and eight digits in a fan. A bar shows 5 centimetres.")
def one_scale(c):
    c.view(0, W, 0, H)
    eusthenopteron(c, frame(0.78, TOP, S), width=0.45, n=34, ray=0.3)
    tiktaalik(c, frame(2.7, TOP, S), width=0.6)
    acanthostega(c, frame(4.38, TOP, S), width=0.55)
    for x, t in ((0.78, "Eusthenopteron"), (2.68, "Tiktaalik"), (4.4, "Acanthostega")):
        say(c, x, H - 0.09, "\\textit{" + t + "}")
    for k, (col, t) in enumerate(((ONE, "humerus"), (TWO, "radius, ulna"), (MANY, "small bones"), (DIGIT, "digits"))):
        y = 1.42 - 0.215 * k
        c.polygon([(0.12, y - 0.06), (0.28, y - 0.06), (0.28, y + 0.06), (0.12, y + 0.06)], fill=fill_of(col), color="ink", width=0.6)
        say(c, 0.36, y, t, pos="right")
    x0, y = 4.0, 0.42
    c.segment((x0, y), (x0 + 5 * S, y), color="ink", width=2.4)
    say(c, x0 + 2.5 * S, y - 0.15, "5 cm")

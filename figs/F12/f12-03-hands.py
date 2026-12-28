"""F12, Chapter 3, fig:f12-03-hands (05-hands-boards-and-raw-meat.md). Samples with bacteria of the gut, of each 100: 44 without washing, 23 after water, 8 after soap."""

from _f12_03 import FAINT, dot, hand, head, put, rect, say, w
from bhb.figlib import figure

W, H = w(1), 3.20
PW = W / 3
S = 0.105
SPOTS = [(-0.07, 0.42), (-0.24, 0.32), (0.10, 0.38), (0.25, 0.24), (-0.46, 0.11), (-0.08, 0.20), (-0.12, -0.06), (0.08, -0.12), (0.18, 0.0), (0.0, -0.28), (-0.24, -0.14), (0.07, 0.17),
         (-0.22, 0.14), (0.13, -0.30), (-0.03, 0.06), (0.22, 0.12), (-0.07, 0.55), (-0.36, -0.02)]
KEEP = [range(18), (0, 3, 4, 6, 7, 9, 11, 14, 15), (4, 6, 9)]


@figure("f12-03-hands", size=(W, H), aspect="equal",
        alt="Three hands side by side, and under each a field of 100 small squares. Left, not washed: a hand with many coloured spots; 44 of the 100 squares are filled. Middle, "
            "water only: a hand with some spots; 23 squares are filled. Right, water and soap: a hand with a few spots; 8 squares are filled.")
def hands(c):
    c.view(0, W, 0, H)
    for i, (name, n) in enumerate([("not washed", 44), ("water only", 23), ("water and soap", 8)]):
        x = PW * (i + 0.5)
        head(c, x, H - 0.12, name)
        hand(c, put(x, 2.26, 1.12))
        for j in KEEP[i]:
            u, v = SPOTS[j]
            dot(c, x + 1.12 * u, 2.26 + 1.12 * v, 0.036)
        for j in range(100):
            u, v = x + (j % 10 - 5) * S, 1.50 - (j // 10) * S
            rect(c, u + 0.008, v - S + 0.008, u + S - 0.008, v - 0.008, fill="accent" if j < n else FAINT, color=None)
        say(c, x, 0.20, f"{n} of 100")

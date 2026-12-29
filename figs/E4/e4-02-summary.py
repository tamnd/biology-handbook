"""E4, Chapter 2, fig:e4-02-summary (summary.md). The sieves between the living and the drawer of a museum. The number of dots
that pass each sieve is invented; the real loss is far greater."""


from _e4_02 import GREY, LAST, SKIN, say, w
from bhb.figlib import figure

W, H = w(1), 3.4
STEPS = [
    (72, "all that lived", None),
    (30, "a body, or a part, that is not eaten", "eaten, rotted"),
    (13, "buried before it falls apart", "left on the surface"),
    (6, "held and hardened in the ground", "dissolved"),
    (3, "raised again to the surface", "still below, or melted"),
    (1, "seen by a person who stops", "worn away unseen"),
]


@figure("e4-02-summary", size=(W, H), aspect="equal",
        alt="Six rows of dots, each shorter than the one above. All that lived: seventy-two dots. Not eaten: thirty. Buried before it falls apart: thirteen. Held and hardened in the ground: six. Raised again to the surface:"
            " three. Seen by a person who stops: one coloured dot. The losses are named between the rows.")
def sieves(c):
    c.view(0, W, 0, H)
    y = 3.18
    for k, (n, t, loss) in enumerate(STEPS):
        per = 36
        gap = 0.061
        for i in range(n):
            r, u = divmod(i, per)
            last = k == len(STEPS) - 1
            c.circle((0.09 + gap * u, y + 0.045 - 0.085 * r), 0.026 if not last else 0.05, fill=LAST if last else SKIN, color="ink", width=0.4, n=16)
        say(c, 2.36, y, t, pos="right")
        if k < len(STEPS) - 1:
            yy = y - 0.29
            c.path([(0.05, yy), (2.26, yy)], color=GREY, width=1.2, dash="dashed")
            say(c, 5.24, yy, STEPS[k + 1][2], pos="left", color="mutedtext")
        y -= 0.58

"""F6, Chapter 16, fig:f6-16-tree. The versions of the sparrow program, with a mistake and its repair."""

from _f6_16 import bend, commit, say, w
from bhb.figlib import figure

W, H = w(1), 2.62
X = [0.42 + 0.742 * i for i in range(7)]
Y, SIDE = 1.02, 1.90
WORDS = ["count", "README", "mistake", "picture", "repair", "test", "note"]


@figure("f6-16-tree", size=(W, H), aspect="equal",
        alt="Seven versions on one line, from the first count to the note about each run. The third has a cross. An "
            "arrow leads from the fifth, the repair, back over it. After the sixth a side branch leaves with one version.")
def tree(c):
    c.view(0, W, 0, H)
    c.segment((X[0], Y), (X[6] + 0.32, Y), color="ink", width=1.8)
    c.segment((X[5], Y), (X[6], SIDE), color="ink", width=1.8)
    for i, x in enumerate(X):
        commit(c, x, Y, 0.145, {2: "bad", 4: "good"}.get(i, ""))
        say(c, x, Y - 0.34, WORDS[i], color="accent" if i == 2 else "ink")
    commit(c, X[6], SIDE, 0.145, "side")
    c.path(bend((X[4] - 0.03, Y + 0.20), (X[2] + 0.05, Y + 0.20), 0.42), color="accent", width=1.8, arrow="->")
    say(c, X[3], Y + 0.90, "takes back", color="accent")
    say(c, X[6], SIDE + 0.32, "an idea")
    say(c, X[5] - 0.34, SIDE - 0.02, "birds", pos="center")
    c.arrow((X[0] - 0.14, 0.28), (X[6] + 0.32, 0.28), color="muted", width=1.0)
    say(c, X[0] + 0.02, 0.12, "older", color="muted")
    say(c, X[6], 0.12, "newer", color="muted")

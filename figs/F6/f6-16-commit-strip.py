"""F6, Chapter 16, fig:f6-16-commit-strip. The way of a file into the trail, in three steps."""

from _f6_16 import HEAD, commit, head, say, sheet, w
from bhb.figlib import figure, tint

W, H = w(1), 2.72
X = [0.88, 2.65, 4.42]


@figure("f6-16-commit-strip", size=(W, H), aspect="equal",
        alt="Three steps. First you change two sheets in the folder. Then git add puts one of them on a tray. Then git "
            "commit takes a picture of the tray and ties it to the row of older pictures.")
def commit_strip(c):
    c.view(0, W, 0, H)
    for x, words in zip(X, ("change", "git add", "git commit")):
        head(c, x, 2.56, words)
    for a, b in ((X[0], X[1]), (X[1], X[2])):
        c.arrow((a + 0.74, 1.45), (b - 0.76, 1.45), width=1.4)
    # 1: the folder with two changed sheets
    sheet(c, X[0] - 0.46, 1.30, 0.42, 0.90, lines=4)
    sheet(c, X[0] + 0.06, 1.30, 0.42, 0.90, lines=4)
    c.polygon([(X[0] - 0.62, 0.72), (X[0] + 0.62, 0.72), (X[0] + 0.62, 1.50), (X[0] - 0.62, 1.50)], fill=HEAD, color="ink", width=1.0)
    say(c, X[0], 1.11, "your folder")
    # 2: the tray
    sheet(c, X[1] - 0.21, 1.02, 0.42, 0.90, lines=4)
    c.polygon([(X[1] - 0.56, 1.02), (X[1] - 0.48, 0.80), (X[1] + 0.48, 0.80), (X[1] + 0.56, 1.02), (X[1] + 0.48, 1.02), (X[1] + 0.43, 0.88), (X[1] - 0.43, 0.88), (X[1] - 0.48, 1.02)], fill=tint("ink", 0.72), color="ink", width=0.9)
    # 3: the pictures
    y = 1.45
    c.segment((X[2] - 0.52, y), (X[2] + 0.44, y), color="ink", width=1.5)
    commit(c, X[2] - 0.46, y, 0.12)
    commit(c, X[2] - 0.06, y, 0.12)
    c.circle((X[2] + 0.48, y), 0.29, n=50, fill=tint("series1", 0.80), color="ink", width=1.5)
    sheet(c, X[2] + 0.375, y - 0.165, 0.21, 0.33, lines=2, k=0.8)
    say(c, X[0], 0.36, "as often as you like")
    say(c, X[1], 0.36, "what belongs together")
    say(c, X[2], 0.36, "a version with a name")

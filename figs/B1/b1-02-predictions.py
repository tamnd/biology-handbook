"""B1, Chapter 2, fig:b1-02-predictions (section 1). Three flasks and what the two ideas say about them."""

from _b1_02 import CUT, PALE, SHADE, SHORT, SWAN, flask, head, say, w
from bhb.figlib import figure

W, H = w(1), 3.05
X = (1.52, 2.72, 4.02, W - 0.01)
Y = (1.62, 1.12, 0.62, 0.06)


@figure("b1-02-predictions", size=(W, H), aspect="equal",
        alt="A table with three flasks across the top. The first has a short open neck. The second has a long neck bent down and up again, with an open tip. The "
            "third has a bent neck that has been cut off. Below are three rows. Broth makes life: cloudy, cloudy, cloudy. Life comes in with dust: cloudy, clear, "
            "cloudy. Result: three empty boxes with question marks.")
def table(c):
    c.view(0, W, 0, H)
    mid = [(a + b) / 2 for a, b in zip(X, X[1:], strict=False)]
    s = 0.33
    flask(c, mid[0], 2.10, s, neck=SHORT)
    flask(c, mid[1] - 0.28, 2.10, s, neck=SWAN)
    flask(c, mid[2], 2.10, s, neck=CUT, jag=True)
    for (a, b), words in zip(((0, 1), (1, 2), (2, 3)), (("cloudy",) * 3, ("cloudy", "clear", "cloudy"), ("?",) * 3), strict=True):
        for k, t in enumerate(words):
            c.polygon([(X[k] + 0.04, Y[b] + 0.03), (X[k + 1] - 0.04, Y[b] + 0.03), (X[k + 1] - 0.04, Y[a] - 0.03), (X[k] + 0.04, Y[a] - 0.03)],
                      fill={"cloudy": PALE, "clear": SHADE, "?": "white"}[t], color="ink" if t == "?" else None, width=0.9)
            (head if t == "clear" else say)(c, mid[k], (Y[a] + Y[b]) / 2, t)
    for a, b, words in ((0, 1, ("Broth", "makes life")), (1, 2, ("Life comes in", "with dust"))):
        m = (Y[a] + Y[b]) / 2
        say(c, 0.02, m + 0.10, words[0], pos="right")
        say(c, 0.02, m - 0.10, words[1], pos="right")
    say(c, 0.02, (Y[2] + Y[3]) / 2, "Result", pos="right")

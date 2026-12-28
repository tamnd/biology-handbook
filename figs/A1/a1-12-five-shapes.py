"""A1, Chapter 12, fig:a1-12-five-shapes (section 4). The five living groups of echinoderms as one plan in five shapes."""

from _a1_12 import CODE, brittle, cucumber, feather, say, starfish, urchin, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.35
X = [0.53, 1.62, 2.7, 3.73, 4.76]
NAMES = ["feather star", "starfish", "brittle star", "sea urchin", "sea cucumber"]
WORDS = ["opened", "spread", "thin", "closed", "rolled"]


@figure("a1-12-five-shapes", size=(W, H), aspect="equal",
        alt="Five drawings in a row, each with an open dot for the mouth and coloured lines for the rows of tube feet: a feather star with raised arms and the mouth on top, a"
            " starfish, a brittle star with thin arms, a sea urchin as a ball with spines, and a sea cucumber as a long roll with the mouth at its right end.")
def five(c):
    c.view(0, W, 0, H)
    feather(c, X[0], 1.13, 0.78)
    starfish(c, X[1], 1.43, 0.52)
    brittle(c, X[2], 1.43, 0.53)
    urchin(c, X[3], 1.42, 0.32)
    cucumber(c, X[4] - 0.04, 1.43, 0.86)
    for x, name, word in zip(X, NAMES, WORDS, strict=True):
        say(c, x, 0.62, name)
        say(c, x, 2.2, "\\textit{" + word + "}")
    c.circle((1.72, 0.1), 0.045, fill="white", color="ink", width=0.8, n=24)
    say(c, 1.83, 0.1, "mouth", pos="right")
    c.segment((2.75, 0.1), (3.05, 0.1), color="accent", width=1.6)
    say(c, 3.12, 0.1, "row of tube feet", pos="right")

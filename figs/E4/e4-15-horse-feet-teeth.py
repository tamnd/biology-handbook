"""E4, Chapter 15, fig:e4-15-horse-feet-teeth (04-horses-are-a-bush.md). The front foot and a cheek tooth of three horses, after the
descriptions and photographs of the Florida Museum; our own simple shapes. Feet to one height, teeth to one width. The gum is restored."""

from _e4_15 import foot, lead, line, say, tooth, w
from bhb.figlib import figure, tint

W, H = w(1), 3.6
X = (1.22, 2.86, 4.42)
GUM = 1.18


@figure("e4-15-horse-feet-teeth", size=(W, H), aspect="equal",
        alt="Three columns with a front foot above and a cheek tooth below. Hyracotherium, 55 million years ago: four spreading toes, and a crown lower than it is wide. Merychippus, 17 million"
            " years ago: a large middle toe with a small toe on each side that hardly reaches the ground, and a tall crown. Equus, today: one toe with a wide hoof and two thin splint bones, and a"
            " crown several times as tall as wide. The middle toe is coloured. A dashed line marks the gum.")
def feet_teeth(c):
    c.view(0, W, 0, H)
    for x, name, age in zip(X, ("Hyracotherium", "Merychippus", "Equus"), ("55 million years ago", "17 million years ago", "today")):
        say(c, x, 3.49, rf"\textit{{{name}}}")
        say(c, x, 3.31, age, color="mutedtext")
        foot(c, name, x, 1.72, 1.06)
        line(c, (x - 0.55, 1.715), (x + 0.55, 1.715), color="muted", width=0.8)
    c.polygon([(0.62, 0.02), (5.0, 0.02), (5.0, GUM), (0.62, GUM)], fill=tint("rna", 0.90), color=None)
    tooth(c, X[0], 1.40, 0.40, 0.24, 0.42)
    tooth(c, X[1], 1.40, 0.40, 0.70, 0.22)
    tooth(c, X[2], 1.40, 0.40, 1.14, 0.12)
    line(c, (0.62, GUM), (5.0, GUM), dash="dashed", width=0.8, color="accent")
    say(c, 0.02, 2.45, ["front", "foot"], pos="right")
    say(c, 0.02, 0.78, ["cheek", "tooth"], pos="right")
    say(c, 0.02, GUM, "gum", pos="right")
    say(c, 5.02, 2.25, ["splint", "bone"], pos="center")
    lead(c, (4.85, 2.34), (4.60, 2.45))

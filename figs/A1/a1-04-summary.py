"""A1, Chapter 4, fig:a1-04-summary (summary.md). The three animals, the two trees and the evidence for each."""

from importlib import import_module

from _a1_04 import CODE, LINE, fork_tree, lines, w  # noqa: F401
from bhb.figlib import figure

icons = import_module("a1-04-chapter-map")

W, H = w(1), 3.5
THREE = ((icons.pump, ["sponge:", "pumps water", "through its body"]), (icons.jelly, ["comb jelly:", "swims with eight", "comb rows"]),
         (icons.flat, ["placozoan:", "digests under", "its body"]))
SIDES = (("sponges first", ["models that allow for", "differences between places"], ("sponges", "combs")),
         ("comb jellies first", ["most models, and shared", "mixed chromosomes"], ("combs", "sponges")))


@figure("a1-04-summary", size=(W, H), aspect="equal",
        alt="Top row, three boxes: a sponge pumps water through its body; a comb jelly swims with eight comb rows; a placozoan digests"
            " under its body. Below, two small trees, sponges first and comb jellies first, with a question mark between them and"
            " the evidence under each. Last line: the question is open.")
def summary(c):
    c.view(0, W, 0, H)
    d = W / 3
    for k, (icon, words) in enumerate(THREE):
        c.rounded_rect(d * k + 0.04, 2.7, d * (k + 1) - 0.04, 3.46, 0.06, color="ink", width=0.9, fill="white")
        icon(c, d * k + (0.42 if k == 0 else 0.36), 3.08)
        lines(c, d * k + 0.7, 3.08 + LINE, words, pos="right", gap=0)
    names = {"sponges": "sponges", "combs": "comb jellies"}
    for k, (title, why, first) in enumerate(SIDES):
        x = W * (0.25 + 0.5 * k)
        c.text((x, 2.45), "\\strut " + title, color="accent")
        fork_tree(c, "abc", x - 0.95, x - 0.05, 2.1, 0.3, stem=0.12, width=1.2, names=False)
        for j, name in enumerate((names[first[0]], names[first[1]], "all others")):
            c.text((x - 0.03, 2.1 - 0.3 * j), "\\strut " + name, pos="right")
        lines(c, x, 1.02, why)
    c.circle((W / 2, 1.8), 0.17, color="accent", width=1.2, fill="white", n=40)
    c.text((W / 2, 1.8), "\\strut ?", color="accent")
    c.segment((0.04, 0.55), (W - 0.04, 0.55), color="light", width=0.8)
    c.text((W / 2, 0.3), "\\strut the question is open")

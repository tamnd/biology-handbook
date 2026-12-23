"""F3, Chapter 3, fig:chapter-map. The path of the chapter: the six functional groups in the order the chapter meets
them, from the hydroxyl of an alcohol to the carbonyl. Each group keeps its own colour through the whole chapter. Not
to scale.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    ("hydroxyl group", r"-\mathrm{OH}", "Hydroxyl", ["alcohols", "and sugars"]),
    ("carboxyl group", r"-\mathrm{COOH}", "Carboxyl", ["the acids", "of the body"]),
    ("amino group", r"-\mathrm{NH_2}", "Amino", ["amines and", "amino acids"]),
    ("thiol group", r"-\mathrm{SH}", "Thiol", ["cysteine", "and bridges"]),
    ("phosphate group", r"-\mathrm{OPO_3}", "Phosphate", ["ATP, DNA", "and RNA"]),
    ("carbonyl group", r"\mathrm{C{=}O}", "Carbonyl", ["sugars,", "a look ahead"]),
]


@figure("f3-03-chapter-map", size=(w(0.95), 2.6), aspect="auto",
        alt="A path with six stops, left to right, each a functional group in its own colour, drawn as a small"
            " formula with its name and an example. Hydroxyl, minus O H, blue, in alcohols and sugars. Carboxyl, minus"
            " C O O H, dark red, the acids of the body. Amino, minus N H 2, magenta, in amines and amino acids. Thiol,"
            " minus S H, olive, in cysteine and its bridges. Phosphate, minus O P O 3, orange, in ATP, DNA and RNA."
            " Carbonyl, C double bond O, purple, in sugars and marked a look ahead to a later chapter.")
def chapter_map(c):
    xs = [1.0 + 2.0 * k for k in range(len(STOPS))]
    c.path([(0.3, 0), (xs[-1] + 0.7, 0)], color="muted", width=1.2, arrow="->")
    for x, (group, formula, name, note) in zip(xs, STOPS):
        col = GROUPS[group]
        c.point((x, 0), color=col, r=3.0)
        c.label((x, 1.0), formula, color=col, size="footnotesize")
        c.text((x, 0.45), name, pos="above", size="footnotesize", color=col)
        for k, line in enumerate(note):
            c.text((x, -0.5 - 0.44 * k), line, pos="below", size="footnotesize", color="mutedtext")

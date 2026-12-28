"""F1, Chapter 3, fig:summary. The envelope method on one picture: split into factors, bracket each low and high, take
the geometric mean, multiply, then check from a second direction.
"""

from _f1_03 import CODE, w  # noqa: F401
from _f1_shapes import leaf, tree  # noqa: F401
from bhb.figlib import figure


@figure("f1-03-summary", size=(w(0.9), 3.3), aspect="equal",
        alt="The envelope method shown as a chain of four steps across the page. Step one, split: one box"
            " labelled leaves on a tree branches into four smaller boxes, leaves per twig, twigs per branch,"
            " branches per limb, limbs per tree. Step two, bracket: each small box gets a low and a high value,"
            " such as 20 and 80. Step three, geometric mean: each bracket collapses to its geometric mean, the"
            " square root of low times high, giving 40, 20, 20, 6. Step four, multiply: the four means multiply"
            " to about ten to the fifth leaves, written with a range from six thousand to one and a half million"
            " below it. A curved arrow labelled check from a second direction loops back from the answer to a"
            " small sketch of a tree with leaves on the ground under it.")
def summary(c):
    # the unit of the canvas is one inch
    for x, words in ((0.72, "1. split"), (1.88, "2. bracket"), (2.92, "3. geometric mean"), (4.1, "4. multiply")):
        c.text((x, 2.4), "\\strut " + words, size="footnotesize", color="mutedtext")
    # step 1: the unknown branches into four factors
    c.rounded_rect(0.0, 1.95, 1.45, 2.23, r=0.05, color="accent", width=1.0)
    c.text((0.725, 2.09), "leaves on a tree", size="footnotesize", color="accent")
    rows = [("leaves per twig", "$20$ to $80$", "$\\sqrt{20\\times80}=40$"),
            ("twigs per branch", "$10$ to $40$", "$\\sqrt{10\\times40}=20$"),
            ("branches per limb", "$10$ to $40$", "$\\sqrt{10\\times40}=20$"),
            ("limbs per tree", "$3$ to $12$", "$\\sqrt{3\\times12}=6$")]
    c.segment((0.05, 1.95), (0.05, 0.42), color="muted", width=0.8)
    for i, (words, bracket, mean) in enumerate(rows):
        y = 1.65 - 0.41 * i
        c.segment((0.05, y), (0.15, y), color="muted", width=0.8)
        c.rounded_rect(0.15, y - 0.14, 1.45, y + 0.14, r=0.04, width=0.9)
        c.text((0.8, y), words, size="footnotesize")
        # steps 2 and 3: the bracket of each factor and its geometric mean
        c.text((1.88, y), bracket, size="footnotesize")
        c.text((2.92, y), mean, size="footnotesize")
    # step 4: the product and its range
    c.rounded_rect(3.5, 0.86, 4.7, 1.42, r=0.05, color="accent", width=1.0)
    c.text((4.1, 1.27), "$40\\times20\\times20\\times6$", size="footnotesize", color="accent")
    c.text((4.1, 1.03), "$\\approx 10^{5}$ leaves", size="small", color="accent")
    c.text((4.1, 0.7), "\\strut range $6\\times10^{3}$", size="footnotesize", color="mutedtext")
    c.text((4.1, 0.51), "\\strut to $1.5\\times10^{6}$", size="footnotesize", color="mutedtext")
    # the loop back: check from a second direction, the area of the leaves over the ground
    c.spline([(4.1, 0.36), (3.75, -0.08), (2.9, -0.25), (1.85, -0.3)], color="accent", width=0.9, dash="dashed",
             arrow="->")
    c.text((2.9, -0.47), "\\strut check from a second direction", size="footnotesize", color="accent")
    c.segment((0.9, -0.56), (1.75, -0.56), color="muted", width=0.9)
    tree(c, 1.3, -0.56, 0.62)
    for x, a in ((0.95, 8), (1.1, 170), (1.52, 10), (1.72, 172)):
        leaf(c, x, -0.53, a, 0.11, fill="white")

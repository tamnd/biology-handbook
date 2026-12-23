"""F1, Chapter 3, fig:summary. The envelope method on one picture: split into factors, bracket each low and high, take
the geometric mean, multiply, then check from a second direction.
"""

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-03-summary", size=(w(0.9), 3.2), aspect="auto",
        alt="The envelope method shown as a chain of four steps across the page. Step one, split: one box labelled"
            " leaves on a tree branches into four smaller boxes, leaves per twig, twigs per branch, branches per limb,"
            " limbs per tree. Step two, bracket: each small box gets a low and a high value, such as 20 and 80. Step"
            " three, geometric mean: each bracket collapses to its geometric mean, the square root of low times high,"
            " giving 40, 20, 20, 6. Step four, multiply: the four means multiply to about ten to the fifth leaves,"
            " written with a range from six thousand to two million below it. A curved arrow labelled check from a"
            " second direction loops back from the answer to a small leaf-area sketch.")
def summary(c):
    cols = [0.0, 3.4, 6.8, 10.2]
    heads = ["1. split", "2. bracket", "3. geometric mean", "4. multiply"]
    for x, h in zip(cols, heads):
        c.text((x + 0.9, 3.1), h, pos="center", size="footnotesize", color="muted")
    # step 1: the factor boxes
    c.rounded_rect(-0.1, 2.3, 1.9, 2.8, r=0.06, color="accent")
    c.text((0.9, 2.55), "leaves on a tree", pos="center", size="footnotesize", color="accent")
    facs = ["leaves/twig", "twigs/branch", "branches/limb", "limbs/tree"]
    for i, f in enumerate(facs):
        y = 1.8 - i * 0.55
        c.rounded_rect(-0.1, y - 0.22, 1.9, y + 0.22, r=0.04, color="ink")
        c.text((0.9, y), f, pos="center", size="footnotesize", color="ink")
    # step 2: the brackets
    brs = ["$20$ to $80$", "$10$ to $40$", "$10$ to $40$", "$3$ to $12$"]
    for i, b in enumerate(brs):
        y = 1.8 - i * 0.55
        c.text((4.3, y), b, pos="center", size="footnotesize", color="ink")
    # step 3: the geometric means
    gms = ["$40$", "$20$", "$20$", "$6$"]
    for i, g in enumerate(gms):
        y = 1.8 - i * 0.55
        c.text((6.9, y), "$\\sqrt{\\ }\\ =$ " + g, pos="center", size="footnotesize", color="ink")
    # step 4: the product and its range
    c.rounded_rect(9.0, 1.2, 11.4, 2.3, r=0.06, color="accent")
    c.text((10.2, 1.95), "$40\\times20\\times20\\times6$", pos="center", size="footnotesize", color="accent")
    c.text((10.2, 1.55), "$\\approx 10^{5}$ leaves", pos="center", size="small", color="accent")
    c.text((10.2, 0.85), "range $6\\times10^{3}$ to $1.5\\times10^{6}$", pos="center", size="footnotesize", color="muted")
    # the loop back: check from a second direction
    c.spline([(10.2, 0.75), (7.0, -0.3), (2.0, -0.3), (0.9, 0.3)], color="accent", width=0.8, dash="dashed")
    c.arrow((1.3, -0.05), (0.9, 0.35), color="accent", width=0.7)
    c.text((6.0, -0.55), "check from a second direction", pos="center", size="footnotesize", color="accent")
    # the small leaf-area sketch returned to
    c.circle((0.9, 0.75), 0.3, color="ink", fill="light")

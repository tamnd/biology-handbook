"""F11, Chapter 5, fig:tell-or-keep. One row of facts, two value sentences and two conclusions."""

from _f11_05 import CODE, mid, slab, stone, w  # noqa: F401
from bhb.figlib import figure

FACTS = [("each child has", "the risk of 1/2"), ("there is", "no cure yet"), ("the father", "said no")]


@figure("f11-05-tell-or-keep", size=(w(1), 2.25), aspect="equal",
        alt="Two buildings on one common row of three grey stones, the facts: each child has the risk of 1/2;"
            " there is no cure yet; the father said no. On the left a stone with a double outline, the value:"
            " who can be hurt by silence has a claim to know. The slab on top reads: tell the daughter. On "
            "the right a stone with a double outline: a secret given to a doctor is kept. The slab on top "
            "reads: keep the secret. Between the two stands a dashed stone: what can she still do with the "
            "news?")
def tell_or_keep(c):
    wide = 5.27 / 3
    for k, lines in enumerate(FACTS):
        stone(c, 0.01 + wide * k + 0.02, 0.02, 0.01 + wide * (k + 1) - 0.02, 0.57)
        mid(c, 0.01 + wide * (k + 0.5), 0.295, lines)
    for x0, x1, lines, name in ((0.03, 2.05, ("who can be hurt", "by silence has", "a claim to know"), "tell the daughter"),
                                (3.24, 5.26, ("a secret given", "to a doctor", "is kept"), "keep the secret")):
        stone(c, x0, 0.61, x1, 1.4, "value")
        mid(c, (x0 + x1) / 2, 1.005, lines)
        slab(c, x0 - 0.02, 1.44, x1 + 0.02, 1.8)
        mid(c, (x0 + x1) / 2, 1.62, name)
    stone(c, 2.12, 0.61, 3.17, 1.4, "missing")
    mid(c, 2.645, 1.005, ("what can she", "still do with", "the news?"))

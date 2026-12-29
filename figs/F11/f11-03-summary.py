"""F11, Chapter 3, fig:summary. From harm to a sentence of a rule, and from the sentences to three questions."""

from _f11_03 import CODE, PAPER, box, harm, mid, page, rule, w  # noqa: F401
from bhb.figlib import figure

QUESTIONS = [("Could they", "say no?"), ("Is it worth", "the harm?"), ("Who carries,", "who gets?")]


@figure("f11-03-summary", size=(w(1), 2.75), aspect="equal",
        alt="Three layers joined by arrows, from the bottom to the top. Bottom: five dark circles with the word harm. "
            "Middle: five squares with the words a sentence of a rule. Top: three sheets with the questions: Could they "
            "say no? Is it worth the harm? Who carries, who gets? Beside the layers stands a page with an empty dashed "
            "place and the words: what nobody has written yet.")
def summary(c):
    xs = [0.35 + 0.79 * k for k in range(5)]
    for x in xs:
        harm(c, x, 0.4, 0.12)
        c.segment((x, 0.56), (x, 1.03), color="ink", width=1.2, arrow="->")
        rule(c, x, 1.18, 0.12)
    mid(c, 1.93, 0.13, "harm")
    mid(c, 1.93, 1.46, "a sentence of a rule")
    for k, q in enumerate(QUESTIONS):
        x = 0.64 + 1.29 * k
        box(c, x - 0.59, 2.06, x + 0.59, 2.62, fill=PAPER, width=1.2)
        mid(c, x, 2.34, q)
        c.segment((x, 1.62), (x, 2.03), color="ink", width=1.2, arrow="->")
    page(c, 4.18, 0.28, 5.26, 2.62, (2.2, 2.08, 1.96, 1.84))
    box(c, 4.25, 0.46, 5.19, 1.98, dash="dashed", width=1.3)
    mid(c, 4.72, 1.22, ("what", "nobody has", "written yet"))

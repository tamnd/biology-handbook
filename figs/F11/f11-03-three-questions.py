"""F11, Chapter 3, fig:three-questions. From the three principles of the Belmont Report to three questions."""

from _f11_03 import CODE, PAPER, box, mid, w  # noqa: F401
from bhb.figlib import figure, tint

COLS = [("respect for persons", "consent", ("Did each one", "say yes, and could", "they say no?")),
        ("beneficence", "weigh risk and good", ("Is it worth the", "harm, and is there", "a way with less?")),
        ("justice", "choose people", ("Who carries", "the risk, and who", "gets the good?"))]
WIDTH = 1.62


@figure("f11-03-three-questions", size=(w(1), 2.6), aspect="equal",
        alt="Three columns with arrows from top to bottom. Respect for persons; consent; Did each one say yes, and could "
            "they say no? Beneficence; weigh risk and good; Is it worth the harm, and is there a way with less? Justice; "
            "choose people; Who carries the risk, and who gets the good?")
def questions(c):
    for k, (principle, task, question) in enumerate(COLS):
        x = 0.86 + 1.785 * k
        a, b = x - WIDTH / 2, x + WIDTH / 2
        c.rounded_rect(a, 2.17, b, 2.53, 0.08, color="series5", width=1.6, fill=tint("series5", 0.75))
        mid(c, x, 2.35, principle)
        c.segment((x, 2.15), (x, 1.88), color="ink", width=1.3, arrow="->")
        box(c, a, 1.5, b, 1.86, fill="white", color="series5", width=1.3)
        mid(c, x, 1.68, task)
        c.segment((x, 1.48), (x, 1.02), color="ink", width=1.3, arrow="->")
        box(c, a, 0.06, b, 1.0, fill=PAPER, width=1.2)
        mid(c, x, 0.7, question)
        c.segment((a + 0.15, 0.2), (b - 0.15, 0.2), color="muted", width=0.8, dash="dashed")

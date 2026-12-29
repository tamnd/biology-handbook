"""F11, Chapter 8, fig:three-questions. The milestone: the forty mice of the plan go through three gates."""

from _f11_08 import CODE, STONE, VALUE, inch, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

GATES = [
    (2.58, "without her?", ("people wear wristbands,", "insects are counted at the", "lamps, old papers are read")),
    (1.78, "with fewer?", ("partners from one litter:", "forty become twenty")),
    (1.08, "with less pain?", ("a nest, a tunnel for lifting,", "a rule for stopping")),
]
M = 1.92                                    # the middle line of the gates


def herd(c, x, y, n):
    """n mice as small ovals in rows of eight."""
    for k in range(n):
        i, j = k % 8, k // 8
        c.circle((x + 0.095 * i, y - 0.095 * j), 0.036, color="ink", width=0.6, fill=tint("series2", 0.5))


@figure("f11-08-three-questions", size=(w(1), 3.55), aspect="equal",
        alt="A flow chart from top to bottom. It starts with a card: the plan, forty mice, six weeks, light at night. "
            "Gate one: without her? An arrow to the right leads out to a card: people wear wristbands, insects are "
            "counted at the lamps, old papers are read. An arrow down reads: the rest needs mice. Gate two: with "
            "fewer? The card beside it: partners from one litter, forty become twenty. Gate three: with less pain? The "
            "card beside it: a nest, a tunnel for lifting, a rule for stopping. An arrow down leads to a last card with "
            "a double outline: is it worth it? A committee weighs. Another arrow leads out of this card: no, the study "
            "does not begin.")
def three_questions(c):
    inch(c)
    c.rounded_rect(M - 0.9, 3.14, M + 0.9, 3.55, 0.05, color="ink", width=1.0, fill=STONE)
    mid(c, M, 3.345, ("the plan: forty mice,", "six weeks, light at night"))
    herd(c, 0.12, 3.53, 40)
    tops = [3.14]
    for k, (y, name, card) in enumerate(GATES):
        c.arrow((M, tops[-1]), (M, y + 0.21), color="ink", width=1.2)
        c.path([(M - 0.88, y), (M - 0.7, y + 0.2), (M + 0.7, y + 0.2), (M + 0.88, y), (M + 0.7, y - 0.2),
                (M - 0.7, y - 0.2)], closed=True, color="ink", width=1.2, fill="white")
        mid(c, M, y, f"{k + 1}~~" + name)
        h = 0.105 + 0.0825 * len(card)
        c.rounded_rect(3.4, y - h, 5.28, y + h, 0.05, color="ink", width=0.9, fill=tint("ink", 0.95))
        words(c, 3.46, y + 0.0825 * (len(card) - 1), card)
        if k == 0:
            c.arrow((M + 0.88, y), (3.39, y), color="ink", width=1.2)
        else:
            c.segment((M + 0.88, y), (3.4, y), color="ink", width=0.9, dash="dashed")
        tops.append(y - 0.2)
    words(c, M + 0.08, 2.18, "the rest needs mice")
    herd(c, 0.12, 2.68, 40)
    herd(c, 0.12, 1.88, 20)
    herd(c, 0.12, 1.18, 20)
    y0, y1 = 0.0, 0.56
    c.arrow((M, tops[-1]), (M, y1 + 0.01), color="ink", width=1.2)
    for d in (0, 0.045):
        c.rounded_rect(M - 0.88 + d, y0 + d, M + 0.88 - d, y1 - d, 0.06, color="ink", width=1.0 - 4 * d,
                       fill=VALUE if d == 0 else None)
    mid(c, M, 0.28, ("is it worth it?", "a committee weighs"))
    c.arrow((M + 0.88, 0.28), (3.39, 0.28), color="ink", width=1.2)
    words(c, 3.46, 0.36, ("no: the study", "does not begin"))

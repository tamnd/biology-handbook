"""F11, Chapter 2, fig:summary. The four lenses in one table, and the lot below them."""

from _f11_02 import CODE, LENSES, SHADOW, bowl, box, lens, mid, sign, tint, w, words  # noqa: F401
from bhb.figlib import figure

ROWS = {"results": (("what comes of it", "for everybody?"), ("who pays", "for the sum")),
        "duties": (("what may we never", "do to a person?"), ("whom to choose when", "all have a claim")),
        "justice": (("who gets, who carries,", "who was asked?"), ("which pattern", "is the fair one")),
        "care": (("who depends", "on whom?"), ("the stranger",))}
STEP = 0.55


@figure("f11-02-summary", size=(w(1), 3.5), aspect="equal",
        alt="A table with four rows and three columns. The columns are headed: lens, asks, does not show. Row one, "
            "results: what comes of it for everybody; who pays for the sum. Row two, duties: what may we never do to a "
            "person; whom to choose when all have a claim. Row three, justice: who gets, who carries, who was asked; "
            "which pattern is the fair one. Row four, care: who depends on whom; the stranger. Below the table a bowl "
            "with slips and the words: when no good reason is left, a fair lot gives each person the chance k divided "
            "by n.")
def summary(c):
    top, x1, x2 = 3.14, 1.5, 3.42
    box(c, 0, top, 5.29, top + 0.32, fill=tint("ink", 0.9))
    for x, head in ((0.08, "lens"), (x1 + 0.03, "asks"), (x2 + 0.03, "does not show")):
        words(c, x, top + 0.16, head)
    for k, name in enumerate(LENSES):
        y = top - STEP * (k + 0.5)
        box(c, x2, y - STEP / 2, 5.29, y + STEP / 2, fill=SHADOW, color="muted", width=0.7)
        box(c, 0, y - STEP / 2, 5.29, y + STEP / 2, color="muted", width=0.7)
        lens(c, 0.32, y + 0.03, 0.2, handle=0.45)
        sign(c, name, 0.32, y + 0.035, 0.68)
        words(c, 0.68, y, name)
        for x, lines in zip((x1 + 0.03, x2 + 0.03), ROWS[name]):
            words(c, x, y + 0.0825 * (len(lines) - 1), lines)
    bowl(c, 0.55, 0.48, 0.85)
    words(c, 1.15, 0.6, "when no good reason is left, a fair lot")
    words(c, 1.15, 0.4, "gives each of $n$ people for $k$ places")
    words(c, 1.15, 0.2, "the same chance, $k/n$")

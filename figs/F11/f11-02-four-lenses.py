"""F11, Chapter 2, fig:four-lenses. One case under four lenses, and below each lens what stays in the shadow."""

from _f11_02 import CODE, LENSES, SHADOW, WOOD, box, lens, mid, oval, sign, w  # noqa: F401
from bhb.figlib import figure

ASKS = {"results": ("how many live,", "and how long?"), "duties": ("what may we", "never do on", "the way?"),
        "justice": ("who carries", "the burden, who", "was asked?"), "care": ("who depends on", "whom, who stays", "with them?")}
HIDES = {"results": ("who pays", "for the sum"), "duties": ("whom to choose", "when all have", "a claim"),
         "justice": ("which pattern", "is the fair one"), "care": ("the stranger", "whom nobody", "has met")}


def small_table(c, x, y):
    """The table with its five sheets, small, inside a glass, and the two places beside it."""
    box(c, x - 0.3, y - 0.07, x + 0.1, y + 0.08, fill=WOOD, width=0.8)
    for k in range(5):
        box(c, x - 0.275 + 0.075 * k, y - 0.035, x - 0.23 + 0.075 * k, y + 0.045, fill="white", width=0.5)
    for d in (0.05, -0.08):
        box(c, x + 0.17, y + d - 0.02, x + 0.3, y + d + 0.055, fill="white", width=0.7)
        box(c, x + 0.21, y + d - 0.02, x + 0.3, y + d + 0.055, fill=SHADOW, width=0.4)


@figure("f11-02-four-lenses", size=(w(1), 3.5), aspect="equal",
        alt="Four round lenses with handles stand in a row, each over the same table with five sheets and two places. "
            "Results: how many live, and how long? Duties: what may we never do on the way? Justice: who carries the "
            "burden, who was asked? Care: who depends on whom, who stays with them? Below each lens lies a grey shadow "
            "with what it does not show. Results: who pays for the sum. Duties: whom to choose when all have a claim. "
            "Justice: which pattern is the fair one. Care: the stranger whom nobody has met.")
def four_lenses(c):
    for k, name in enumerate(LENSES):
        x = 0.66 + 1.323 * k
        mid(c, x, 3.38, name)
        c.path(oval(x, 0.47, 0.64, 0.42), closed=True, color="muted", width=0.6, fill=SHADOW)
        mid(c, x, 0.47, HIDES[name])
        lens(c, x, 2.72, 0.5, handle=0.5, angle=-58)
        sign(c, name, x, 2.87, 0.95)
        small_table(c, x, 2.52)
        mid(c, x, 1.66, ASKS[name])
    mid(c, 2.645, 1.08, "in the shadow of each lens")

"""F9, Chapter 14, fig:f9-14-three-workers. The six orders of three equal workers; A is first in two of them."""

from itertools import permutations

from _f9_14 import CODE, w, words  # noqa: F401
from bhb.figlib import figure, tint

ORDERS = ["".join(p) for p in permutations("ABC")]
assert ORDERS == ["ABC", "ACB", "BAC", "BCA", "CAB", "CBA"]
assert sum(o[0] == "A" for o in ORDERS) == 2


@figure("f9-14-three-workers", size=(w(0.9), 2.95), aspect="equal",
        alt="The six orders of the workers A, B and C: ABC, ACB, BAC, BCA, CAB, CBA. The first places stand in a "
            "frame. A is first in two rows, in colour.")
def three_workers(c):
    c.view(0, 14.25, 0, 8.85)
    x0, dx = 4.0, 3.1
    for k, head in enumerate(("first", "second", "third")):
        words(c, x0 + dx * k, 8.35, [head], color="ink" if k == 0 else "mutedtext")
    c.rounded_rect(x0 - 0.95, 0.2, x0 + 0.95, 7.85, 0.2, color="ink", width=1.2)
    for r, order in enumerate(ORDERS):
        y = 7.2 - 1.27 * r
        for k, who in enumerate(order):
            hit = who == "A" and k == 0
            c.circle((x0 + dx * k, y), 0.48, color="accent" if hit else "muted", width=1.8 if hit else 1.0, fill=tint("accent", 0.7) if hit else "white")
            c.text((x0 + dx * k, y), who, pos="center", size="small", color="ink")
            if k < 2:
                c.arrow((x0 + dx * k + 1.1, y), (x0 + dx * (k + 1) - 0.6, y), color="muted", width=1.0)

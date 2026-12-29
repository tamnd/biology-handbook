"""L1, Chapter 6, fig:l1-06-crane-ledger. The first seven winters of the counts of the Aransas-Wood Buffalo flock: birds in
adult plumage, young birds, and the birds lost since the winter before. Data: data/L1/crane-counts."""

from _l1_06 import CODE, CRANES, crane, frame, rows, slab, w  # noqa: F401
from bhb.figlib import figure, tint

YOUNG = tint("rna", 0.45)


@figure("l1-06-crane-ledger", size=(w(1), 2.75), aspect="auto",
        alt="A bar for each winter from 1938 to 1944. Each bar has a grey part for birds in adult plumage and an orange"
            " part for young birds on top: 14 and 4, 15 and 7, 21 and 5, 13 and 2, 15 and 4, 16 and 5, 15 and 3. Left of"
            " each bar from 1939 on, a dashed box shows the birds lost since the winter before: 3, 1, 13, 0, 3 and 6."
            " The box of 1941 is by far the tallest.")
def crane_ledger(c):
    data = rows(CRANES, "counts.csv")[:7]
    frame(c, (1937.4, 1944.6), (0, 30), "winter that begins in", "birds", xticks=[r["winter"] for r in data],
          yticks=(0, 10, 20, 30))
    last = None
    for r in data:
        x, old, new = r["winter"], r["adults"], r["young"]
        slab(c, x - 0.14, x + 0.3, 0, old, tint("ink", 0.82))
        slab(c, x - 0.14, x + 0.3, old, old + new, YOUNG)
        c.label((x + 0.08, old / 2), f"{old:.0f}", pos="center")
        c.label((x + 0.08, old + new), f"{new:.0f}", pos="above", gap=2, color="ink")
        if last is not None:
            lost = last - old
            if lost:
                slab(c, x - 0.4, x - 0.16, old, last, "white", edge="accent", width=0.9, dash="dashed")
            c.label((x - 0.28, last), f"{lost:.0f}", pos="above", gap=2, color="accent")
        last = old + new
    c.text((1942.4, 29.5), "lost since last winter", pos="right", gap=0, color="accent", size="footnotesize")
    c.text((1942.4, 26.8), "young (top)", pos="right", gap=0, color="ink", size="footnotesize")

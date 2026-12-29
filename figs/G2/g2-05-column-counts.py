"""G2, Chapter 5, fig:g2-05-column-counts. The most common base at each place of 53 promoters, without any choice of boxes."""

from _g2_05 import BASE, CODE, inch, rows, say  # noqa: F401
from bhb.figlib import figure

STEP, UNIT = 0.082, 1.7 / 45


@figure(
    "g2-05-column-counts",
    size=(5.29, 2.75),
    alt=(
        "A bar chart with 57 bars, one for each place from -50 to 7. The height is the number of promoters, out of 53, that have the most common base at this place. Most bars are between 16 and 26 high. "
        "Three bars at the places -36, -35 and -34 are 42 or 43 high and carry the letters T, T and G. Around place -10 a group of bars is about 30 high, with the letters A and T."
    ))
def column_counts(c):
    inch(c)
    data = rows("columns.csv")
    x0 = 0.0
    for k, r in enumerate(data):
        base = max("ACGT", key=lambda b: int(r[b]))
        n, x = int(r[base]), x0 + (k + 1) * STEP
        c.path([(x - 0.036, 0), (x - 0.036, n * UNIT), (x + 0.036, n * UNIT), (x + 0.036, 0)], closed=True, fill=BASE[base], color="ink", width=0.4)
        if n >= 28:
            c.text((x, n * UNIT), base, pos="above", gap=1.5)
        if r["place"] in ("-50", "-40", "-30", "-20", "-10", "1"):
            c.text((x, -0.04), f"${r['place']}$", pos="below", gap=1.5)
            c.path([(x, 0), (x, -0.05)], width=0.7)
    right = x0 + 58 * STEP
    c.path([(x0, 0), (right, 0)], width=0.8)
    c.arrow((x0, 0), (x0, 50 * UNIT), width=0.8)
    for t in (0, 10, 20, 30, 40):
        c.path([(x0, t * UNIT), (x0 - 0.04, t * UNIT)], width=0.7)
        c.text((x0 - 0.05, t * UNIT), str(t), pos="left", gap=1)
    c.text((x0 - 0.25, 53.5 * UNIT), "promoters with the most common base", pos="right", gap=0)
    c.text((right / 2, -0.42), "place (1 is the first base of the message)")

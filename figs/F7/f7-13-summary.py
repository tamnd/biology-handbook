"""F7, Chapter 13, fig:f7-13-summary. The chapter on one page."""

from _f7_13 import CODE, PALE, YELLOW, antibody, band, blob, box, card, head, inch, say, slab, well
from bhb.figlib import figure

W, H = 2.55, 1.6


@figure(
    "f7-13-summary",
    size=(5.29, 3.5),
    alt=(
        "Four panels. The hand: an antibody on a patch of X. Three marks: a band for the size, a yellow well for the "
        "amount, a slice with brown islands for the place. The test: a lane with the gene has a band, the lane without it "
        "is empty. A second way: a bar for the value of a yes, 0.40 before, 0.75 after the first way and 0.96 after the second."
    ))
def summary(c):
    inch(c)
    at = [(1.3, 0.0), (3.99, 0.0), (1.3, -1.75), (3.99, -1.75)]
    for (x, y), name in zip(at, ("The hand", "Three marks", "The test", "A second way"), strict=True):
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        head(c, x - W / 2 + 0.08, y + H / 2 - 0.17, name, pos="right", gap=0)
    x, y = at[0]
    blob(c, x - 0.35, y - 0.36, 0.26, "series1", seed=2)
    antibody(c, x - 0.12, y - 0.1, 0.62, width=3.6)
    c.segment((x - 0.25, y - 0.14), (x + 0.32, y - 0.34), color="muted", width=0.8)
    say(c, x + 0.35, y - 0.34, "a patch", pos="right", gap=0)
    x, y = at[1]
    c.rounded_rect(x - 1.1, y - 0.3, x - 0.5, y + 0.25, 0.02, fill=PALE, color="ink", width=0.8)
    band(c, x - 0.95, y + 0.05, 0.33, 0.22)
    band(c, x - 0.65, y + 0.05, 1.0, 0.22)
    well(c, x, y - 0.3, 0.42, 0.55, 0.7, YELLOW)
    slab(c, x + 0.8, y - 0.03, 0.3, n=44)
    for dx, words in ((-0.8, "size"), (0.0, "amount"), (0.8, "place")):
        say(c, x + dx, y - 0.56, words)
    x, y = at[2]
    c.rounded_rect(x - 0.72, y - 0.32, x + 0.72, y + 0.28, 0.02, fill=PALE, color="ink", width=0.8)
    band(c, x - 0.36, y + 0.08, 1.0, 0.5, high=0.14)
    for dx in (-0.36, 0.36):
        band(c, x + dx, y - 0.17, 0.7, 0.5, "muted")
    say(c, x - 0.36, y - 0.56, "with gene")
    say(c, x + 0.42, y - 0.56, "no gene")
    x, y = at[3]
    for k, (v, words) in enumerate(((0.40, "before"), (0.75, "1st way"), (0.96, "2nd way"))):
        u = x - 0.8 + 0.8 * k
        box(c, u - 0.2, y - 0.42, u + 0.2, y - 0.42 + 0.72 * v, fill=("white", "series1", "ink")[k], color="ink", width=0.8)
        c.text((u, y - 0.42 + 0.72 * v + 0.1), f"${v:.2f}$")
        say(c, u, y - 0.57, words)

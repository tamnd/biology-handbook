"""F7, Chapter 2, fig:f7-02-summary. Four questions and the controls that answer them."""

from _f7_02 import CODE, PALE, WARN, band, card, envelope, head, inch, say, tube  # noqa: F401
from bhb.figlib import figure

W, H = 2.55, 1.5


@figure(
    "f7-02-summary",
    size=(5.29, 3.3),
    alt=(
        "Four panels. From the sample? Water dark, known sample bright, spiked sample bright. Is it X? The lane "
        "without the gene is empty. The amount? One band divided by another. Reader or place? An envelope and a "
        "plate with scattered wells."
    ))
def summary(c):
    inch(c)
    for k, title in enumerate(("Is it from the sample?", "Is it X?", "Is it the amount?", "Is it the reader or the place?")):
        x = W / 2 + (W + 0.16) * (k % 2)
        y = -(H + 0.13) * (k // 2)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        head(c, x, y + H / 2 - 0.17, title)
        if k == 0:
            for dx, fill, s, name in ((-0.78, "#CFE3F5", 0, "water"), (0, "#D9A95B", 0.9, "known"), (0.78, "#E9D9B4", 0.9, "spiked")):
                tube(c, x + dx - 0.2, y + 0.05, fill=fill, h=0.5, w=0.2)
                c.rounded_rect(x + dx + 0.0, y - 0.2, x + dx + 0.38, y + 0.3, 0.02, fill=PALE, color="ink", width=0.8)
                band(c, x + dx + 0.19, y + 0.02, s, 0.28)
                say(c, x + dx + 0.04, y - 0.47, name)
        elif k == 1:
            c.rounded_rect(x - 0.9, y - 0.26, x + 0.9, y + 0.32, 0.02, fill=PALE, color="ink", width=0.8)
            for dx, s in ((-0.45, 0.95), (0.45, 0)):
                band(c, x + dx, y + 0.13, s, 0.55, "series1", 0.12)
                band(c, x + dx, y - 0.12, 0.7, 0.55, "muted", 0.1)
            say(c, x - 0.45, y - 0.47, "with the gene")
            say(c, x + 0.5, y - 0.47, "without it")
        elif k == 2:
            band(c, x - 0.62, y + 0.16, 0.95, 0.6, "series1", 0.14)
            c.segment((x - 0.97, y + 0.02), (x - 0.27, y + 0.02), color="ink", width=1.1)
            band(c, x - 0.62, y - 0.12, 0.7, 0.6, "muted", 0.12)
            say(c, x - 0.18, y + 0.16, "band of X", pos="right", gap=0)
            say(c, x - 0.18, y - 0.12, "loading control", pos="right", gap=0)
            say(c, x, y - 0.47, "does the witness keep still?")
        else:
            envelope(c, x - 0.68, y + 0.03, 0.66, 0.42)
            on = {(0, 2), (1, 6), (2, 0), (2, 4), (3, 7)}
            for r in range(4):
                for j in range(8):
                    rim = r in (0, 3) or j in (0, 7)
                    p = (x + 0.2 + 0.13 * j, y + 0.24 - 0.13 * r)
                    c.circle(p, 0.052, fill=WARN if rim else "white", color="muted", width=0.6)
                    if (r, j) in on:
                        c.circle(p, 0.03, fill="series1", color=None)
            say(c, x - 0.68, y - 0.47, "hidden names")
            say(c, x + 0.65, y - 0.47, "by lot")

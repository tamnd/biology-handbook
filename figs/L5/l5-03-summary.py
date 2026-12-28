"""L5, Chapter 3, fig:l5-03-summary (summary.md). Two ways to a picture, one scale, one test."""

from _l5_03 import CODE, bar, head, put, hibiscus, head_front, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.0
PENCIL = ["outline", "proportions", "parts that matter", "words and arrows", "colour as notes"]
CAMERA = ["whole plant", "leaf, both sides", "stem", "flower, front and side", "fruit"]


@figure("l5-03-summary", size=(W, H), aspect="equal",
        alt="Two columns lead down to one box. Left column, pencil: outline, proportions, parts, words, colour. Right column, camera: whole plant, leaf on both sides, stem, "
            "flower on two sides, fruit. Both lead to a box with the words: a scale in the picture. An arrow leads from it to the last box: another person can name it.")
def summary(c):
    c.view(0, W, 0, H)
    for x0, name, words, icon in ((0.02, "Pencil", PENCIL, 0), (W - 2.52, "Camera", CAMERA, 1)):
        x1 = x0 + 2.50
        c.rounded_rect(x0, 1.34, x1, H - 0.02, 0.08, color="ink", width=1.0, fill="white")
        head(c, x0 + 0.95, H - 0.18, name)
        for i, s in enumerate(words):
            say(c, x0 + 0.12, H - 0.45 - 0.235 * i, s, pos="right")
        if icon == 0:
            hibiscus(c, put(x0 + 2.08, 1.86, 0.80), 0.8)
        else:
            head_front(c, x0 + 2.12, 2.20, 0.32, 0.8)
    for x in (1.27, W - 1.27):
        c.arrow((x, 1.32), (x, 1.04), width=1.6)
    c.rounded_rect(0.60, 0.62, W - 0.60, 1.02, 0.07, color="ink", width=1.0, fill="white")
    bar(c, 1.00, 0.82, 0.60)
    say(c, W / 2 + 0.35, 0.82, "a scale in the picture")
    c.arrow((W / 2, 0.60), (W / 2, 0.40), width=1.6)
    c.rounded_rect(0.60, 0.02, W - 0.60, 0.38, 0.07, color="accent", width=1.8, fill="white")
    say(c, W / 2, 0.20, "another person can name it")

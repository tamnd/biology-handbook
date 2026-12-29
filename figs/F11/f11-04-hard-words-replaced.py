"""F11, Chapter 4, fig:hard-words-replaced. The invented form before and after, line by line."""

from _f11_04 import CODE, box, hx, mid, tint, w  # noqa: F401
from bhb.figlib import figure

ROWS = [(("salivary", "specimens"), ("your spit",), "new words"),
        (("an indefinite", "period"), ("five years",), "a new promise"),
        (("research", "of any kind"), ("only sleep", "and light"), "a new promise"),
        (("identifiable or", "de-identified"), ("a number,", "not your name"), "a new promise"),
        (("not necessarily", "destroyed"), ("destroyed", "when you ask"), "a new promise")]


@figure("f11-04-hard-words-replaced", size=(w(1), 3.5), aspect="equal",
        alt="Two sheets of paper side by side, before and after, with five arrows from the left to the right. "
            "Salivary specimens becomes your spit. An indefinite period becomes five years. Research of any kind "
            "becomes only sleep and light. Identifiable or de-identified becomes a number, not your name. Not "
            "necessarily destroyed becomes destroyed when you ask. The first arrow is marked: new words. The "
            "other four are marked: a new promise. Below the left sheet: 107 words, longest sentence 81. Below "
            "the right sheet: 79 words, longest sentence 14.")
def hard_words(c):
    a0, a1, b0, b1 = 0.02, 1.95, 3.34, 5.27
    top, step = 3.05, 0.5
    low = top - 5 * step - 0.1
    for x0, x1, name in ((a0, a1, "before"), (b0, b1, "after")):
        box(c, x0 + 0.05, low - 0.05, x1 + 0.05, top - 0.05, fill=tint("ink", 0.7), width=0.7)
        box(c, x0, low, x1, top, fill="white", width=1.0)
        mid(c, (x0 + x1) / 2, top + 0.13, name)
    for k, (old, new, kind) in enumerate(ROWS):
        y = top - 0.3 - k * step
        if k:
            for x0, x1 in ((a0, a1), (b0, b1)):
                c.segment((x0 + 0.15, y + step / 2), (x1 - 0.15, y + step / 2), color="light", width=0.8)
        mid(c, (a0 + a1) / 2, y, old)
        mid(c, (b0 + b1) / 2, y, new)
        first = k == 0
        c.segment((a1 + 0.12, y - 0.05), (b0 - 0.08, y - 0.05), color="muted" if first else "series5",
                  width=1.2 if first else 2.0, arrow="->", dash="dashed" if first else "solid")
        mid(c, (a1 + b0) / 2 + 0.02, y + 0.09, kind)
    mid(c, (a0 + a1) / 2, low - 0.27, ("107 words,", "longest sentence 81"))
    mid(c, (b0 + b1) / 2, low - 0.27, ("79 words,", "longest sentence 14"))

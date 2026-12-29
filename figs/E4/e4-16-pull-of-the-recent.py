"""E4, Chapter 16, fig:e4-16-pull-of-the-recent (03-the-curve-counted-twice.md). Two genera with the same two fossils and two counted ranges. Made-up ages."""

from _e4_16 import box, brachiopod, line, say, tint, w
from bhb.figlib import figure

W, H = w(1), 2.25


@figure("e4-16-pull-of-the-recent", size=(W, H), aspect="equal",
        alt="Two rows over a time axis that ends at today, with made-up finds. Upper row: a genus that died out, with fossils at 50 and 40 million years ago; its counted range is a short bar between "
            "the two. Lower row: a genus that lives today, with fossils at the same two ages; its counted range is a long bar from 50 million years ago to a shell at today. The part from 40 to "
            "today is dashed and marked no fossil.")
def pull(c):
    c.view(0, W, 0, H)
    at = lambda t: 4.85 - t * 0.076                                                  # noqa: E731
    base, up, low = 0.46, 1.62, 0.86
    line(c, (at(60), base), (at(0), base), width=1.0)
    for t in range(0, 61, 10):
        line(c, (at(t), base), (at(t), base - 0.05), width=0.8)
        if t:
            say(c, at(t), base - 0.15, str(t))
    say(c, at(0), base - 0.15, "today")
    say(c, at(30), 0.11, "million years ago")
    line(c, (at(0), base), (at(0), 2.1), color="muted", width=0.8, dash="dashed")
    for y, words in ((up, "a genus that died out"), (low, "a genus that lives today")):
        say(c, at(59), y + 0.32, words, pos="right")
        box(c, at(50), y - 0.075, at(40), y + 0.075, tint("rna", 0.50), width=0.8)
        for t in (50, 40):
            c.circle((at(t), y), 0.06, fill="ink", color="ink", width=0.5, n=30)
    c.polygon([(at(40), low - 0.075), (at(0), low - 0.075), (at(0), low + 0.075), (at(40), low + 0.075)], fill=tint("accent", 0.80), color=None)
    for y in (low - 0.075, low + 0.075):
        line(c, (at(40), y), (at(0), y), color="accent", width=1.0, dash="dashed")
    c.circle((at(40), low), 0.06, fill="ink", color="ink", width=0.5, n=30)
    say(c, at(17), low + 0.18, "no fossil", color="accent")
    brachiopod(c, at(0), low - 0.09, 0.34, ribs=7, fill="white")
    say(c, at(38), up, "counts for 10 million years", pos="right")
    say(c, at(19), low - 0.19, "counts for 50 million years")

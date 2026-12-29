"""F9, Chapter 4, fig:f9-04-testimony. The way of Itti Achudem's testimony, and what can get lost at each step."""

from _f9_04 import CODE, box, w, words  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.45
STEPS = [["Itti", "Achudem", "", "Malayalam", "Cochin, 1675"], ["Emanuel", "Carneiro", "", "Portuguese"],
         ["Christian", "Herman de", "Donep", "", "Latin"], ["the printed", "book", "", "Amsterdam,", "1678"],
         ["Linnaeus", "", "Uppsala,", "1753"]]
LOST = [["a sound"], ["a meaning"], ["a detail"], ["the speaker"]]


@figure("f9-04-testimony", size=(W, H), aspect="equal", alt="Five boxes joined by arrows. Itti Achudem, Malayalam, Cochin 1675. Emanuel Carneiro, Portuguese. "
             "Christian Herman de Donep, Latin. The printed book, Amsterdam 1678. Linnaeus, Uppsala 1753. Under "
             "the arrows: a sound, a meaning, a detail, the speaker. Below stand three physicians, and their "
             "servants without a name. A strip shows the spellings Tsjetti-Mandaru, 1686, and Tsietti-mandaru, "
             "1753.")
def testimony(c):
    c.view(0, W, 0.3, 0.3 + H)
    wd, ht, y = 0.86, 0.92, 2.22
    gap = (W - 0.04 - 5 * wd) / 4
    for k, lines in enumerate(STEPS):
        x = 0.02 + wd / 2 + k * (wd + gap)
        c.rounded_rect(x - wd / 2, y - ht / 2, x + wd / 2, y + ht / 2, 0.05, color="accent" if k == 0 else "ink",
                       fill=tint("accent", 0.85) if k == 0 else "white", width=1.4 if k == 0 else 0.9)
        cut = lines.index("")
        name, rest = lines[:cut], lines[cut + 1:]
        words(c, x, y + 0.02 + 0.085 * len(rest), name, color="ink")
        words(c, x, y - 0.02 - 0.085 * len(name), rest)
        if k < 4:
            c.arrow((x + wd / 2 + 0.02, y), (x + wd / 2 + gap - 0.02, y), color="ink", width=1.4)
            mid = x + wd / 2 + gap / 2
            c.segment((mid, y - 0.1), (mid, 1.62), color="muted", width=0.6, dash="dashed")
            words(c, mid, 1.52, LOST[k])
    # the second testimony
    words(c, 0.02, 1.02, ["a second testimony"], pos="right")
    box(c, 0.67, 0.6, 1.3, 0.42, ["three Brahmin", "physicians"], color="ink")
    c.arrow((1.35, 0.6), (1.57, 0.6), color="ink", width=1.0)
    c.rounded_rect(1.6, 0.39, 2.66, 0.81, 0.05, color="muted", fill="white", width=0.9, dash="dashed")
    words(c, 2.13, 0.6, ["their servants,", "no name"], color="ink")
    # the spellings
    words(c, 2.98, 1.02, ["one name, two spellings"], pos="right")
    for y, name, year in ((0.7, "Tsjetti-Mandaru", "1686"), (0.44, "Tsietti-mandaru", "1753")):
        words(c, 2.98, y, [name], color="ink", pos="right")
        words(c, 4.2, y, [year], pos="right")

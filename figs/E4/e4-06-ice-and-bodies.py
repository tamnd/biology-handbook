"""E4, Chapter 6, fig:e4-06-ice-and-bodies (07-which-of-them-were-animals.md). The dates of the chapter on one line.

Ice: Hoffman and co-workers (2017), Pu and co-workers (2016). Rise of the algae: Brocks and co-workers (2017). The three groups
of fossils: Evans and co-workers (2022). Limits of the periods: the International Chronostratigraphic Chart (2026)."""

from _e4_06 import CODE, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.35


def X(age):
    return 0.18 + (730 - age) * 4.93 / 200


@figure("e4-06-ice-and-bodies", size=(W, H), aspect="equal",
        alt="A line of time from 730 to 530 million years ago. Top row, ice: a long bar from 717 to 659, a second bar that starts between 650 and 639 and ends at 635, and a thin line at 580."
            " Second row, the rise of the algae, 659 to 645. Then three bars like steps: Avalon group, 575 to 560; White Sea group, 560 to 550; Nama group, 550 to 539. At the foot the"
            " periods: Cryogenian from about 720 to about 635, Ediacaran to 538.8, then Cambrian.")
def dates(c):
    c.view(0, W, 0, H)
    ice, ghost = tint("water", 0.35), tint("water", 0.8)

    def bar(a, b, y, fill, h=0.2, dash="solid"):
        c.polygon([(X(a), y), (X(b), y), (X(b), y + h), (X(a), y + h)], fill=fill, color="ink", width=0.8)

    for age, foot in ((635, 0.72), (538.8, 0.98)):
        c.segment((X(age), foot), (X(age), 3.02), color="muted", width=0.6, dash="dashed")
    bar(717, 659, 2.72, ice)
    bar(650, 639, 2.72, ghost)
    bar(639, 635, 2.72, ice)
    c.segment((X(580), 2.68), (X(580), 2.96), color="water", width=2.2)
    say(c, X(688), 3.1, "first long ice age")
    say(c, X(645), 2.55, "second", pos="center")
    say(c, X(580) + 0.09, 2.83, "short ice", pos="right")
    bar(659, 645, 2.08, tint("series3", 0.45))
    say(c, X(659) - 0.08, 2.18, "algae rise in the sea", pos="left")
    for a, b, y, t in ((575, 560, 1.76, "Avalon group"), (560, 550, 1.36, "White Sea group"), (550, 539, 0.96, "Nama group")):
        bar(a, b, y, tint("series2", 0.45))
        say(c, X(a) - 0.08, y + 0.1, t, pos="left")
    # periods
    bar(720, 635, 0.52, tint("muted", 0.55))
    bar(635, 538.8, 0.52, tint("muted", 0.78))
    bar(538.8, 530, 0.52, tint("membrane", 0.4))
    say(c, X(677), 0.62, "Cryogenian")
    say(c, X(587), 0.62, "Ediacaran")
    say(c, W - 0.01, 0.84, "Cambrian", pos="left")
    for age in (720, 680, 640, 600, 560):
        c.segment((X(age), 0.52), (X(age), 0.46), color="ink", width=0.8)
    for age in (720, 680, 640, 600, 560):
        say(c, X(age), 0.35, str(age))
    say(c, W / 2, 0.1, "million years ago")

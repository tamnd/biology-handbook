"""F7, Chapter 4, fig:f7-04-summary. The chapter on one page."""

from _f7_04 import CODE, PAPER, box, card, clock, door, flame, glove, head, inch, sheet, signs, tube  # noqa: F401
from bhb.figlib import figure

W, H = 2.56, 1.62


@figure(
    "f7-04-summary",
    size=(5.29, 3.5),
    alt=(
        "Four panels. Decide: a door with three signs. Protect: a flame, a box, a clock and a glove in a row, with an "
        "arrow from the flame to the glove. Ask: a tube with a sheet of paper tied to it. Write: a page with one line "
        "crossed out and a name at the bottom."
    ))
def summary(c):
    inch(c)
    for k, words in enumerate(("Decide", "Protect", "Ask", "Write")):
        x, y = (k % 2) * 2.7, -(k // 2) * 1.76
        card(c, x, y, x + W, y + H)
        head(c, x + 0.1, y + H - 0.17, words, pos="right", gap=0)
        if k == 0:
            door(c, x + 0.78, y + 0.14, 0.56, 1.12, window=True)
            signs(c, x + 1.5, (y + 1.28, y + 0.9, y + 0.52), w=0.46, h=0.34, s=0.52)
        if k == 1:
            flame(c, x + 0.36, y + 0.6, 1.0)
            c.rounded_rect(x + 0.72, y + 0.6, x + 1.16, y + 1.02, 0.03, fill="white", color="ink", width=2.2)
            clock(c, x + 1.56, y + 0.81, 0.21)
            glove(c, x + 2.16, y + 0.56, 0.9)
            c.arrow((x + 0.26, y + 0.3), (x + 2.28, y + 0.3), color="accent", width=1.8)
        if k == 2:
            tube(c, x + 1.02, y + 0.2, 1.15)
            c.path([(x + 1.16, y + 1.12), (x + 1.42, y + 0.98)], color="ink", width=0.9)
            sheet(c, x + 1.6, y + 0.72, 1.15)
        if k == 3:
            box(c, x + 0.78, y + 0.12, x + 1.78, y + 1.42, fill=PAPER)
            for j, u in enumerate((0.8, 0.62, 0.74, 0.5)):
                v = y + 1.24 - 0.18 * j
                c.segment((x + 0.88, v), (x + 0.88 + u, v), color="muted", width=1.5)
            v = y + 1.24 - 0.36
            c.segment((x + 0.84, v - 0.03), (x + 1.36, v + 0.03), color="accent", width=1.8)
            c.text((x + 1.7, y + 0.27), r"\strut Mai", pos="left", gap=0)

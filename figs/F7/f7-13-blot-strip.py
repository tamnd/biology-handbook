"""F7, Chapter 13, fig:f7-13-blot-strip. From gel to light in six panels."""

from _f7_13 import CODE, PALE, SECOND, SHADE, antibody, band, box, card, inch, say
from bhb.figlib import figure

PANELS = 6

W, H = 1.68, 1.42
SPOTS = ((-0.52, "muted"), (0.0, "series1"), (0.52, "muted"))


def sheet(c, x, y, milk=True):
    box(c, x - 0.76, y - 0.09, x + 0.76, y, fill=PALE, color="ink", width=0.8)
    for dx, col in SPOTS:
        c.circle((x + dx, y + 0.06), 0.075, fill=SHADE if col == "muted" else col, color="ink", width=0.7)
    if milk:
        for dx in (-0.69, -0.34, -0.21, 0.21, 0.34, 0.69):
            c.circle((x + dx, y + 0.045), 0.045, fill="#F4EBD3", color="muted", width=0.6)


def gel(c, x, y, x_wide=0.6):
    c.rounded_rect(x - x_wide / 2, y - 0.42, x + x_wide / 2, y + 0.42, 0.02, fill="#EAF2F7", color="ink", width=0.8)
    for dy, col, s in ((0.27, "muted", 0.6), (0.08, "series1", 0.9), (-0.1, "muted", 0.8), (-0.28, "muted", 0.5)):
        band(c, x, y + dy, s, x_wide * 0.62, col, 0.08)


def one(c, x, y):
    gel(c, x, y + 0.1)
    c.arrow((x + 0.48, y + 0.48), (x + 0.48, y - 0.28), color="muted", width=1.0)


def two(c, x, y):
    c.rounded_rect(x - 0.46, y - 0.32, x - 0.32, y + 0.52, 0.01, fill="#EAF2F7", color="ink", width=0.8)
    c.rounded_rect(x + 0.32, y - 0.32, x + 0.4, y + 0.52, 0.01, fill=PALE, color="ink", width=0.8)
    for dy, col in ((0.37, "muted"), (0.18, "series1"), (0.0, "muted"), (-0.18, "muted")):
        c.segment((x - 0.39, y + dy - 0.04), (x - 0.39, y + dy + 0.04), color=col, width=3)
        c.arrow((x - 0.28, y + dy), (x + 0.28, y + dy), color=col, width=1.0)


def three(c, x, y):
    sheet(c, x, y)


def four(c, x, y):
    sheet(c, x, y)
    antibody(c, x + 0.11, y + 0.13, 0.36)


def five(c, x, y, light=False):
    sheet(c, x, y)
    p = antibody(c, x + 0.11, y + 0.13, 0.36)
    a, b = p(0, 0.72), p(0, 0.86)
    antibody(c, a[0] - 0.13, a[1] + 0.02, 0.32, turn=42, color=SECOND, enzyme=True, light=light)
    antibody(c, b[0] + 0.13, b[1] - 0.03, 0.32, turn=-42, color=SECOND, enzyme=True, light=light)


def six(c, x, y):
    five(c, x, y, light=True)


STEPS = [("in the gel", one), ("onto the sheet", two), ("cover the rest", three), ("first antibody", four), ("second antibody", five), ("light", six)]


@figure(
    "f7-13-blot-strip",
    size=(5.29, 3.2),
    alt=(
        "Six panels. 1 in the gel: bands in a gel, an arrow points down. 2 onto the sheet: arrows carry each band "
        "sideways to a thin sheet. 3 cover the rest: small pale balls fill the sheet between three proteins. 4 first "
        "antibody: a Y sits on X. 5 second antibody: two paler ones with orange enzymes sit on the first. 6 light: "
        "rays come from the enzymes."
    ))
def strip(c):
    inch(c)
    for k, (words, draw) in enumerate(STEPS):
        x, y = 0.86 + 1.78 * (k % 3), -(k // 3) * 1.56
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        draw(c, x, y - (0.0 if k < 2 else 0.33))
        c.text((x, y - H / 2 + 0.13), rf"\strut\textbf{{{k + 1}}}~" + words)

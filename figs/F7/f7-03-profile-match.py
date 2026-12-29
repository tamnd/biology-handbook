"""F7, Chapter 3, fig:f7-03-profile-match. The profiles of four lines at nine places, and their match with T24."""

from _f7_03 import CODE, PLACES, card, inch, lines, profiles, say  # noqa: F401
from bhb.figlib import BACK, figure

ROWS = [("T24", "bladder"), ("ECV304", "blood vessel"), ("JCA-1", "prostate"), ("PC-3", "prostate")]
SHOWN = {"T24": 100, "ECV304": 96, "JCA-1": 96, "PC-3": 32}


@figure(
    "f7-03-profile-match",
    size=(5.29, 2.9),
    alt=(
        "A table with four rows: T24 bladder, ECV304 blood vessel, JCA-1 prostate, PC-3 prostate. Nine columns are "
        "places in the DNA. Numbers that a row shares with T24 stand on dark ground: nearly all for ECV304 and JCA-1, "
        "four for PC-3. At the right stands the match with T24."
    ))
def profile_match(c):
    inch(c)
    data = profiles()
    dx, dy, x0 = 0.386, 0.56, 1.13
    for i, p in enumerate(PLACES):
        a, b = (p.split("S")[0] + "|S" + p.split("S")[1]) .split("|") if "S" in p else (p, "")
        lines(c, (x0 + i * dx, 0.5), a + "|" + b if b else a, color="muted")
    lines(c, (x0 + 9 * dx + 0.06, 0.5), "match|T24")
    for k, (line, organ) in enumerate(ROWS):
        y = -k * dy
        c.text((-0.18, y + 0.1), r"\strut\textbf{" + line + "}", pos="right", gap=0)
        say(c, -0.18, y - 0.1, organ, pos="right", gap=0)
        if k:
            c.segment((-0.18, y + dy / 2), (x0 + 9 * dx + 0.3, y + dy / 2), color="light", width=0.6)
        shared = total = 0
        for i, p in enumerate(PLACES):
            numbers = data[line][p]
            total += len(numbers) + len(data["T24"][p])
            for j, n in enumerate(numbers):
                yy = y + (0 if len(numbers) == 1 else 0.115 - 0.23 * j)
                on = n in data["T24"][p]
                shared += on
                x = x0 + i * dx
                if on:
                    c.rounded_rect(x - 0.155, yy - 0.1, x + 0.155, yy + 0.1, 0.03, fill="ink", color="ink", width=0.5, layer=BACK)
                c.label((x, yy), n.replace(".", r"\text{.}"), pos="center", color="white" if on else "ink")
        match = round(200 * shared / total)
        assert match == SHOWN[line], (line, match)
        c.label((x0 + 9 * dx + 0.06, y), rf"\mathbf{{{match}\,\%}}", pos="center", color="accent")

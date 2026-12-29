"""F7, Chapter 14, fig:f7-14-search. The measured spectrum against three pieces of nearly the same mass, from candidates.csv."""

from _f7_14 import BLUE, CODE, STAR, Plot, fragments, inch, say, spectrum  # noqa: F401
from bhb.figlib import figure

W, H = 5.29, 3.35
ROWS = (STAR, "NEANTNYNLLSATNSK", "ASYDMSDTLYSYLPK")


@figure(
    "f7-14-search",
    size=(W, H),
    alt=(
        "Above, the measured spectrum from m/z 60 to 1700. Below it three rows of lines at the places where the fragments of three peptides must lie. A line is dark and tall when the spectrum has a peak there, and short and pale when it has none. "
        "NTDGSTDYGILQINSR has 25 dark lines of 30, NEANTNYNLLSATNSK 2 of 30, and ASYDMSDTLYSYLPK 3 of 28."
    ))
def search(c):
    inch(c, W, H)
    box = (0.1, 4.25)
    f = Plot(c, (box[0], 2.32, box[1], 3.2), (60, 1700), (0, 100))
    peaks = spectrum(10226)
    for mz, h in peaks:
        if h >= 0.3:
            f.stick(mz, h, color="ink", width=0.9)
    c.segment((box[0], 2.32), (box[1], 2.32), width=0.8)
    say(c, 4.36, 2.72, "measured", pos="right")
    say(c, 4.36, 2.02, "hits", pos="right")
    for r, piece in enumerate(ROWS):
        y = 1.42 - 0.62 * r
        c.segment((box[0], y), (box[1], y), width=0.6, color="muted")
        n = 0
        for t in fragments(piece).values():
            hit = any(abs(mz - t) <= 0.02 for mz, _ in peaks)
            n += hit
            x = f(t, 0)[0]
            c.segment((x, y), (x, y + (0.24 if hit else 0.1)), color=BLUE if hit else "muted", width=1.5 if hit else 0.8)
        say(c, box[0], y + 0.37, piece, pos="right")
        c.text((4.36, y + 0.12), r"\strut " + f"{n} of {2 * len(piece) - 2}", pos="right", gap=0)
    for t in (200, 600, 1000, 1400):
        x = f(t, 0)[0]
        c.segment((x, 2.32), (x, 2.28), width=0.7)
        c.label((x, 2.27), f"{t}", pos="below", tick=True)
    say(c, f(1650, 0)[0], 2.16, "$m/z$")

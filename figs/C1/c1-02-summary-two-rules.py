"""C1, Chapter 2, fig:summary-two-rules. Where diffusion is enough, and the five ways a larger cell gets out."""

from _c1_kit import inches, lines
from _c1_02 import CODE, D_PROTEIN, ICONS, KEY, LIVING, YEAR, time_dir  # noqa: F401
from bhb.figlib import figure, tint

XEXP = [0, 1, 2, 3, 4, 5, 6]
XLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}",
        r"10\,\mathrm{cm}", r"1\,\mathrm{m}"]
# (exponent of length in micrometres, printed time for a protein)
TIMES = [(0, "0.05 s"), (1, "5 s"), (2, "8 min"), (3, "14 h"), (4, "58 days"), (6, "1,600 years")]
# the escape icons from left to right in inches; the flat and the folded cell are small cells, so an arrow leads
# from them back to the band
PLACES = [("flat", 2.05, 1), ("folded", 2.72, 2), ("mostly empty", 3.35, 0), ("stirred", 3.95, 0), ("long", 4.5, 0)]


@figure("c1-02-summary-two-rules", size=(5.0, 2.9), aspect="auto",
        alt="A line of lengths from 1 micrometre to 1 metre. A shaded band from 1 to 100 micrometres holds "
            "round cells and is marked: diffusion is enough. Beyond it stand the five kinds of cells that "
            "escape, each with a small picture: flat, long, stirred, folded, mostly empty. Above the line, the "
            "time for a protein grows from a twentieth of a second to 14 hours and to 1,600 years.")
def summary_two_rules(c):
    assert abs(time_dir(100, D_PROTEIN) / 60 - 8.33) < 0.1          # 8 minutes at 100 micrometres
    assert abs(time_dir(1000, D_PROTEIN) / 3600 - 13.9) < 0.1       # 14 hours at 1 mm
    assert round(time_dir(1e6, D_PROTEIN) / YEAR) == 1584           # about 1,600 years at 1 m
    inches(c, 5.0, 2.9)
    line = 0.32

    def at(e):
        return 0.32 + 0.7 * e
    # the band where diffusion is enough
    top = 1.45
    c.path([(at(0), line), (at(2), line), (at(2), top), (at(0), top)], color=None, fill=tint(LIVING, 0.82), width=0,
           layer=0)
    lines(c, (at(1), 1.03), "round cells:\\\\diffusion is\\\\enough", color=LIVING)
    # the length line with its distance marks
    c.path([(at(0), line), (4.86, line)], color="ink", width=0.9, arrow="->")
    for e, lab in zip(XEXP, XLAB):
        c.tick((at(e), line), (0, 1))
        c.label((at(e), line), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    # the time for a protein above each mark
    for e, txt in TIMES:
        c.label((at(e), line), txt, pos="above", color=KEY, size="footnotesize", gap=4, math=False)
    # the five ways out
    for name, x, small in PLACES:
        dict(ICONS)[name](c, (x, 2.1), 0.27)
        lines(c, (x, 2.6), name.replace(" ", "\\\\"))
        if small:
            y = 1.8 if small == 1 else 1.86
            q = (at(2) + 0.03, 1.4 if small == 1 else 1.12)
            c.path([(x - 0.1 * small, y - 0.02), q], color="muted", width=0.7, arrow="->")

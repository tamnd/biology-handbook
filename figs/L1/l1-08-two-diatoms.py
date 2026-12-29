"""L1, Chapter 8, fig:l1-08-two-diatoms. Two diatoms at one scale (our own drawing; the
lengths come from Siegel 1998) and the silica that each leaves in the water, the values of Tilman and co-workers as
given in Siegel 1998."""

from _l1_08 import CODE, GREEN, frame, needle, slab, star, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(0.95), 2.7
UM = 1 / 125                    # inches for a micrometre
PH = 2.15


@figure("l1-08-two-diatoms", size=(W, H), panels=3, ratios=(1.55, 1.05, 2.2), aspect="equal",
        alt="A star of eight thin cells, each about 80 micrometres long, and one needle of about 200 micrometres, at one scale with a bar of 50 micrometres. A bar chart of the silica left in"
            " the water: Asterionella 1.0 and Synedra 0.4 micromoles per litre.")
def two_diatoms(a, b, c):
    a.view(0, 1.55, 0, PH)
    b.view(0, 1.05, 0, PH)
    c.view(0, 2.2, 0, PH)
    a.caption, b.caption, c.caption = "\\textit{Asterionella}", "\\textit{Synedra}", "silica left in the water"
    star(a, 0.78, 1.38, 80 * UM)
    a.segment((0.58, 0.42), (0.58 + 50 * UM, 0.42), color="ink", width=1.6)
    a.text((0.58 + 25 * UM, 0.22), "\\strut 50~µm")
    needle(b, 0.52, 1.16, 200 * UM, 84)
    frame(c, (0, 2), (0, 1.0), "", "micromoles per litre", xticks=(0.5, 1.5), xticklabels=["\\textit{Asterionella}", "\\textit{Synedra}"], yticks=(0, 0.5, 1.0), box=(0.38, 0.36, 2.12, 1.60), over=(0.0, 0.18))
    for x, v in ((0.5, 1.0), (1.5, 0.4)):
        x0, y0, wide, high = 0.38, 0.36, 1.74 / 2, 1.24
        slab(c, x0 + (x - 0.25) * wide, x0 + (x + 0.25) * wide, y0, y0 + v * high, tint(GREEN, 0.45))
        c.text((x0 + x * wide, y0 + v * high), f"${v}$", pos="above", gap=2)

"""F3, Chapter 16, fig:summary. Four questions, four charts, one name."""

from _f3_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four panels in a row, each a question and its chart. The first, how heavy, shows a mass spectrum with a"
       " molecular ion ringed. The second, which groups, shows an infrared trace with a carbonyl dip ringed. The"
       " third, what skeleton, shows an NMR spectrum with a triplet and a quartet ringed. The fourth, is it pure,"
       " shows a column with separated bands. Below the row an arrow runs to a single drawn structure, labelled a"
       " named molecule. A caption reads four questions, four charts, one name.")


def ms(c, cx, y):
    c.path([(cx - 0.8, y), (cx + 0.8, y)], color="ink", width=0.6, arrow="->")
    for dx, h in ((-0.5, 0.4), (-0.2, 0.7), (0.1, 0.5), (0.5, 0.35)):
        c.segment((cx + dx, y), (cx + dx, y + h), color="ink", width=0.9)
    c.circle((cx + 0.5, y + 0.35), 0.12, color="accent", width=0.8)


def ir(c, cx, y):
    c.path([(cx - 0.8, y + 0.7), (cx + 0.8, y + 0.7)], color="ink", width=0.9)
    c.path([(cx - 0.1, y + 0.7), (cx, y + 0.2), (cx + 0.1, y + 0.7)], color="ink", width=0.9)
    c.circle((cx, y + 0.3), 0.16, color="accent", width=0.8)


def nmr(c, cx, y):
    c.path([(cx - 0.8, y), (cx + 0.8, y)], color="ink", width=0.6, arrow="->")
    for dx in (-0.6, -0.5, -0.4):
        c.segment((cx + dx, y), (cx + dx, y + 0.6), color="ink", width=0.8)
    for dx in (0.3, 0.4, 0.5, 0.6):
        c.segment((cx + dx, y), (cx + dx, y + 0.7), color="ink", width=0.8)
    c.circle((cx - 0.5, y + 0.3), 0.22, color="accent", width=0.8)
    c.circle((cx + 0.45, y + 0.35), 0.24, color="accent", width=0.8)


def column(c, cx, y):
    c.path([(cx - 0.25, y + 0.7), (cx - 0.25, y), (cx + 0.25, y), (cx + 0.25, y + 0.7)], color="muted", width=0.9)
    for dy, col in ((0.15, "plastid"), (0.35, "rna"), (0.55, "accent")):
        c.region([(cx - 0.25, y + dy - 0.05), (cx + 0.25, y + dy - 0.05),
                  (cx + 0.25, y + dy + 0.05), (cx - 0.25, y + dy + 0.05)], color=col, k=0.6)


PANELS = [("how heavy", ms), ("which groups", ir), ("what skeleton", nmr), ("is it pure", column)]


@figure("f3-16-summary", size=(w(0.97), 3.3), aspect="auto", alt=ALT)
def summary(c):
    xs = [1.6, 4.4, 7.2, 10.0]
    y = 1.9
    for (title, draw), cx in zip(PANELS, xs):
        c.text((cx, y + 1.0), title, pos="center", size="scriptsize", color="accent")
        draw(c, cx, y)
        c.arrow((cx, y - 0.15), (5.8, 0.95), color="light", width=0.6)
    c.label((5.8, 0.7), r"\mathrm{CH_3COOH}", pos="center", size="footnotesize", color="ink")
    c.text((5.8, 0.4), "a named molecule", pos="center", size="scriptsize", color="ink")
    c.text((5.8, 0.08), "four questions, four charts, one name", pos="center", size="footnotesize", color="ink")

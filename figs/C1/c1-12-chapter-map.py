"""C1, Chapter 12, fig:chapter-map. The path through the chapter, drawn at one cell: the signal molecule outside, the
receptor in the skin, the relay inside with a branch for cyclic AMP and one for calcium, and the response. A loop
below, the switch-off, returns from the response to the start. Section 5 stands beside a row of other cells and section
6 beside a wrong idea, crossed out. A map, not to scale."""

from bhb.figlib import figure
from bhb.figlib import tint

from _c1_12 import MESSENGER, RECEPTOR, RELAY_INK, RESPONSE, SIGNAL, SKIN

CODE = "C1"

HH = 0.62

# Each stop: centre, label, colour, section number, half-width of its box.
STOPS = (
    ((1.7, 6.5), "signal molecule", SIGNAL, 1, 1.5),
    ((5.0, 6.5), "receptor", RECEPTOR, 2, 1.1),
    ((7.9, 6.5), "relay", RELAY_INK, 3, 1.0),
    ((10.8, 6.5), "response", RESPONSE, 4, 1.1),
)


def box(c, cen, text, col, half):
    c.rounded_rect(cen[0] - half, cen[1] - HH, cen[0] + half, cen[1] + HH, 0.22, color=col, width=1.2)
    c.text(cen, text, pos="center", color=col, math=False)


@figure("c1-12-chapter-map", size=(4.77, 3.0),
        alt="A path of four stops drawn at one cell: signal molecule outside, receptor in the skin, relay inside with "
            "two branches labelled cyclic AMP and calcium, and response. A dashed loop below, marked switch off, "
            "returns from the response to the signal molecule. Section numbers 1 to 4 stand at the stops. Below, "
            "section 5 marks a row of three other cells and section 6 marks a crossed-out wrong idea.")
def chapter_map(c):
    # the cell: a skin wall at the left, the inside to its right
    c.segment((3.0, 2.2), (3.0, 7.6), color=SKIN, width=2.2)
    c.text((3.0, 7.9), "skin", pos="above", color=SKIN, math=False)

    for cen, text, col, num, half in STOPS:
        box(c, cen, text, col, half)
        c.label((cen[0] - half + 0.1, cen[1] + HH - 0.06), str(num), pos="above right", color="accent",
                size="footnotesize")

    # the path along the top
    for a, b in zip(STOPS, STOPS[1:]):
        c.arrow((a[0][0] + a[4], a[0][1]), (b[0][0] - b[4], b[0][1]), color=RELAY_INK, width=1.1)

    # the two branches under the relay
    for dx, name, col in ((-0.9, "cyclic AMP", MESSENGER), (0.9, "calcium", MESSENGER)):
        c.arrow((7.9, 6.5 - HH), (7.9 + dx, 5.1), color=col, width=0.9)
        c.text((7.9 + dx, 4.9), name, pos="below", color=col, math=False)

    # the switch-off loop, from the response back to the signal molecule
    c.path([(10.8, 6.5 - HH), (10.8, 3.4), (1.7, 3.4), (1.7, 6.5 - HH)],
           color="muted", dash="dashed", arrow="->")
    c.text((6.1, 3.4), "switch off", pos="below", color="muted", math=False)

    # 5: a row of other cells
    for i in range(3):
        c.circle((1.2 + i * 1.1, 1.0), 0.42, fill=tint(SKIN, 0.6), color=SKIN, width=1.0)
    c.label((0.5, 1.7), "5", pos="above right", color="accent", size="footnotesize")
    c.text((1.2, 0.2), "other cells", pos="below", color="muted", math=False)

    # 6: a wrong idea, crossed out
    c.rounded_rect(8.4, 0.5, 11.2, 1.5, 0.2, color="muted", width=1.0)
    c.text((9.8, 1.0), "a wrong idea", pos="center", color="muted", math=False)
    c.segment((8.4, 0.5), (11.2, 1.5), color="accent", width=1.4)
    c.segment((8.4, 1.5), (11.2, 0.5), color="accent", width=1.4)
    c.label((8.4, 1.7), "6", pos="above right", color="accent", size="footnotesize")

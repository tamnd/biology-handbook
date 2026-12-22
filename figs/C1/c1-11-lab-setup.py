"""C1, Chapter 11, fig:lab-setup. The same block of onion from each bulb, three warm treatments and a cold control,
and a phone over a slide to look. A drawing of our own, not to scale."""

from bhb.figlib import figure, tint
from bhb.figlib.bio import not_to_scale

CODE = "C1"

CUPS = [("water", "water"), ("baking soda", "water"), ("lemon", "water"), ("cold", "water")]
WATER, FLESH = "water", "plastid"


@figure("c1-11-lab-setup", size=(4.98, 2.7), aspect="equal",
        alt="Three scenes, not to scale. Left, an onion with a wedge cut out and a small block of the soft inner "
            "flesh marked. Middle, four cups on a tray, labelled water, water with baking soda, water with lemon, "
            "and cold, each holding a block of flesh. Right, a phone with a clip lens over a slide that holds a smear "
            "of cells in a drop of water.")
def lab_setup(c):
    _onion(c, 0.0)
    _cups(c, 15.0)
    _phone(c, 35.0)
    not_to_scale(c, (24.0, -3.4), pos="below")


def _onion(c, x):
    c.circle((x + 4, 5.0), 4.2, fill=tint(FLESH, 0.7), color="ink", width=0.9)
    for r in (3.2, 2.2, 1.2):
        c.circle((x + 4, 5.0), r, color="muted", width=0.5)
    # a wedge cut out
    c.polygon([(x + 4, 5.0), (x + 8.0, 7.6), (x + 8.0, 2.4)], fill="white", color="ink", width=0.8)
    # the small block of soft inner flesh, marked in the accent
    c.rounded_rect(x + 4.6, 4.4, x + 6.0, 5.6, 0.2, fill=tint("accent", 0.5), color="accent", width=1.0)
    c.text((x + 4, -0.6), r"\text{a block of inner flesh}", pos="below", color="ink")


def _cups(c, x):
    for i, (name, _) in enumerate(CUPS):
        cx = x + i * 4.2
        c.polygon([(cx, 1.0), (cx + 3.0, 1.0), (cx + 2.6, 4.4), (cx + 0.4, 4.4)],
                  fill=tint(WATER, 0.3), color="ink", width=0.8)
        c.rounded_rect(cx + 1.1, 2.0, cx + 1.9, 2.8, 0.1, fill=tint(FLESH, 0.5), color="accent", width=0.8)
        label = {"water": r"\text{water}", "baking soda": r"\text{soda}", "lemon": r"\text{lemon}",
                 "cold": r"\text{cold}"}[name]
        c.text((cx + 1.5, 0.6), label, pos="below", color="ink")
    c.text((x + 6.6, 6.0), r"\text{three warm, one cold}", pos="above", color="mutedtext")
    c.polygon([(x - 0.4, 1.0), (x + 17.2, 1.0), (x + 17.0, 0.2), (x - 0.2, 0.2)], fill=tint("membrane", 0.4),
              color="ink", width=0.6)      # the tray


def _phone(c, x):
    c.rounded_rect(x, 1.0, x + 4.0, 9.0, 0.6, fill=tint("membrane", 0.4), color="ink", width=0.9)
    c.circle((x + 2.0, 7.4), 0.8, fill="white", color="ink", width=0.8)      # the clip lens
    c.circle((x + 2.0, 7.4), 0.4, color="muted", width=0.5)
    c.polygon([(x - 1.0, 4.0), (x + 5.0, 4.0), (x + 5.0, 2.6), (x - 1.0, 2.6)], fill="white", color="ink", width=0.8)
    c.circle((x + 2.0, 3.3), 0.5, fill=tint(WATER, 0.3), color=WATER, width=0.7)   # the drop of cells
    c.text((x + 2.0, 2.0), r"\text{slide}", pos="below", color="ink")
    c.text((x + 2.0, 9.4), r"\text{phone and lens}", pos="above", color="ink")

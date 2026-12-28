"""L5, Chapter 9, fig:l5-09-four-tracks (01-four-prints-in-the-mud.md). Four prints at one scale."""

from _l5_09 import MUD, civet_print, dog_print, heron_print, press, put, rat_fore, rat_hind, say, w
from bhb.figlib import figure

W, H = w(1), 3.2
S = 0.172                 # inches on the page for one centimetre of ground


@figure("l5-09-four-tracks", size=(W, H), aspect="equal",
        alt="Four prints in mud above a scale bar of 5 centimetres. Dog: four toes with claw points and a pad with three corners. Palm civet: five toes in an "
            "arc before a broad pad. Grey heron: three long toes in front and one behind. Brown rat: a small fore print with four toes and a hind print with five.")
def four_tracks(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.02, 0.62, W - 0.02, H - 0.02, 0.08, fill=MUD, color=None)
    y = 1.80
    press(c, dog_print(), put(0.72, y, S))
    press(c, civet_print(), put(1.92, y, S))
    press(c, heron_print(), put(3.25, y - 0.18, S))
    press(c, rat_fore(), put(4.62, y + 0.42, S), light=0.010, width=0.4)
    press(c, rat_hind(), put(4.62, y - 0.22, S), light=0.010, width=0.4)
    for x, name in ((0.72, "dog"), (1.92, "palm civet"), (3.25, "grey heron"), (4.62, "brown rat")):
        say(c, x, 0.46, name)
    say(c, 4.86, y + 0.42, "fore", pos="right")
    say(c, 4.86, y - 0.22, "hind", pos="right")
    x0 = 0.72 - 2.5 * S
    c.segment((x0, 0.12), (x0 + 5 * S, 0.12), width=1.6)
    for x in (x0, x0 + 5 * S):
        c.segment((x, 0.07), (x, 0.17), width=1.2)
    say(c, x0 + 5 * S + 0.05, 0.12, "5 cm", pos="right")

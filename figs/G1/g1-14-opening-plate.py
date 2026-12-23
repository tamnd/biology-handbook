"""G1, Chapter 14, fig:opening-plate. Haemophilia among the descendants of Queen Victoria, drawn as a pedigree over
three generations. Victoria was a carrier; the trait fell on her sons and grandsons and passed unseen through her
carrier daughters. This is the historical case that opens the chapter.
"""

from _g1_14 import (CODE, descent, droponly, female, gen_label, male, mate, w)  # noqa: F401
from bhb.figlib import figure


@figure("g1-14-opening-plate", size=(w(1), 3.4), aspect="equal",
        alt="A family tree over three generations, rows labelled I, II and III from top to bottom. Row I is Queen"
            " Victoria, drawn as a circle with a central dot to mark a carrier, joined by a mating line to her"
            " husband, drawn as an open square. Row II holds three of their children who descend from that mating: a"
            " daughter who is a carrier and her husband on the left, a son in the middle drawn as a filled square"
            " with a diagonal slash, meaning he was affected by haemophilia and has died, and a daughter who is a"
            " carrier with her husband on the right. Row III holds the grandchildren: under the left daughter, a"
            " filled square for an affected grandson and a dotted circle for a carrier granddaughter; under the"
            " right daughter, a filled square for an affected grandson. The affected people are all male; the trait"
            " passes through the unaffected carrier daughters.")
def opening_plate(c):
    yI, yII, yIII = 6.4, 3.9, 1.4
    gen_label(c, 0.2, yI, "I")
    gen_label(c, 0.2, yII, "II")
    gen_label(c, 0.2, yIII, "III")

    # I: Victoria (carrier) and Albert
    vx, ax = 5.0, 6.3
    female(c, vx, yI, carrier=True)
    male(c, ax, yI)
    mate(c, vx, ax, yI)
    pmid = (vx + ax) / 2

    # II: Alice (carrier) + husband, Leopold (affected, died), Beatrice (carrier) + husband
    alice, alice_h = 2.1, 1.0
    leo = 5.0
    beat, beat_h = 7.1, 8.2
    female(c, alice, yII, carrier=True)
    male(c, alice_h, yII)
    mate(c, alice_h, alice, yII)
    male(c, leo, yII, affected=True, dead=True)
    female(c, beat, yII, carrier=True)
    male(c, beat_h, yII)
    mate(c, beat, beat_h, yII)
    descent(c, pmid, yI, [alice, leo, beat], yII)

    # III: Alice's children (affected son, carrier daughter); Beatrice's child (affected son)
    amid = (alice + alice_h) / 2
    descent(c, amid, yII, [1.0, 2.2], yIII)
    male(c, 1.0, yIII, affected=True)
    female(c, 2.2, yIII, carrier=True)
    bmid = (beat + beat_h) / 2
    droponly(c, bmid, yII, bmid, yIII)
    male(c, bmid, yIII, affected=True)

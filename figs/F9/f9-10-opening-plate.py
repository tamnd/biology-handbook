"""F9, Chapter 10, fig:opening-plate. The words of the certificate of 1958 as Senator Kennedy read them aloud on 8 March
1973 [@senate1973, page 1038], beside a list of what they leave out. We did not see the sheet: frame and seal are ours.
"""

from _f9_10 import CODE, box, w, words  # noqa: F401
from bhb.figlib import figure


@figure("f9-10-opening-plate", size=(w(1), 2.95), aspect="equal",
        alt="Two sheets side by side. The left sheet is a certificate in a double frame, with a seal drawn as an "
            "empty circle. It reads: U.S. Public Health Service. This certificate is awarded in grateful recognition "
            "of 25 years of participation in the Tuskegee Medical Research Study. The right sheet is a plain list "
            "with the heading, what it does not say, and three lines, each beside an empty box: the name of the "
            "illness; that a cure exists; that the holder was never asked. A note below reads: the words are as read "
            "to the Senate in 1973, the layout is ours.")
def opening_plate(c):
    box(c, 0.0, 0.3, 2.95, 2.95, width=1.4)
    box(c, 0.08, 0.38, 2.87, 2.87, width=0.7, color="muted")
    c.text((1.475, 2.58), "U.S. Public Health Service", pos="center", size="small")
    c.segment((0.9, 2.38), (2.05, 2.38), color="muted", width=0.7)
    words(c, 1.475, 2.12, ["This certificate is awarded", "in grateful recognition of", "25 years of participation",
                           "in the Tuskegee Medical", "Research Study."], pos="center", step=0.19)
    c.circle((1.475, 0.8), 0.25, color="ink", width=1.0)
    c.circle((1.475, 0.8), 0.19, color="muted", width=0.6)
    box(c, 3.2, 0.3, 5.29, 2.95, width=1.0)
    c.text((4.245, 2.58), "what it does not say", pos="center", size="small", color="accent")
    c.segment((3.4, 2.38), (5.09, 2.38), color="muted", width=0.7)
    for y, lines in ((2.0, ["the name", "of the illness"]), (1.42, ["that a cure exists"]),
                     (0.98, ["that the holder", "was never asked"])):
        box(c, 3.4, y - 0.07, 3.54, y + 0.07, width=0.9)
        words(c, 3.6, y, lines, step=0.18)
    c.text((2.645, 0.1), "the words are as read to the Senate in 1973, the layout is ours", pos="center",
           size="footnotesize", color="mutedtext")

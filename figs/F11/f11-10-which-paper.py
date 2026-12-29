"""F11, Chapter 10, fig:which-paper. Three questions of Decree 59/2017 of Viet Nam on genetic resources, Articles 7 and 20
[@nd59of2017], with the change of 2026 as the national report describes it [@vnreport2026]. A summary and no legal advice.
"""

from _f11_10 import CODE, box, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [
    (("Is the collector foreign?",), ("a licence for any purpose,", "with a partner institute", "in Viet Nam")),
    (("Is it for profit?",), ("a licence, and a contract", "with the provider")),
    (("Does the material", "leave the country?"), ("a request to send it abroad,", "with a letter from the", "institute there")),
]
STEP, H = 0.86, 0.6


@figure("f11-10-which-paper", size=(w(1), 3.3), aspect="equal",
        alt="Three questions from top to bottom, each with an answer box to the right. Is the collector foreign? Yes: a "
            "licence for any purpose, with a partner institute in Viet Nam. If no: is it for profit? Yes: a licence and "
            "a contract with the provider. If no: does the material leave the country? Yes: a request to send it "
            "abroad, with a letter from the institute there. If no, a last box: no licence under this decree; ask the "
            "owner of the land, the reserve and your university.")
def which_paper(c):
    for k, (q, a) in enumerate(ROWS):
        y = 2.95 - STEP * k
        c.rounded_rect(0.02, y - H / 2, 2.1, y + H / 2, 0.14, color="ink", width=1.1, fill=tint("ink", 0.9))
        mid(c, 1.06, y, q)
        c.segment((2.12, y), (2.86, y), color="ink", width=1.3, arrow="->")
        mid(c, 2.46, y + 0.11, "yes")
        box(c, 2.9, y - H / 2, 5.27, y + H / 2, fill="white")
        mid(c, 4.085, y, a)
        c.segment((1.06, y - H / 2 - 0.01), (1.06, y - STEP + H / 2 + 0.02), color="ink", width=1.3, arrow="->")
        words(c, 1.1, y - STEP / 2 + 0.02, "no")
    y = 2.95 - 3 * STEP
    box(c, 0.02, y - 0.25, 5.27, y + H / 2, fill="white", dash="dashed")
    mid(c, 2.645, y + 0.02, ("no licence under this decree; ask the owner of the land,", "the reserve and your university"))

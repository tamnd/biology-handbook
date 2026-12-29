"""F11, Chapter 3, fig:opening-plate. The first sentence of the Nuremberg Code on four tickets, each with a question."""

from _f11_03 import CODE, PAPER, box, lens, mid, w  # noqa: F401
from bhb.figlib import figure, tint

TICKETS = [("The voluntary", 1.42, 2.62, 2.34, ("who was", "forced?"), -1),
           ("consent", 2.82, 3.87, 2.34, ("who was", "not asked?"), 1),
           ("of the human subject", 1.62, 3.67, 1.68, ("who was", "treated as", "a thing?"), -1),
           ("is absolutely essential", 1.62, 3.67, 1.02, ("who said", "that it", "could wait?"), 1)]


@figure("f11-03-opening-plate", size=(w(1), 3.0), aspect="equal",
        alt="A sheet with one sentence on four tickets: The voluntary consent of the human subject is absolutely "
            "essential. A line leads from each ticket to a question. The voluntary: who was forced? Consent: who was "
            "not asked? Of the human subject: who was treated as a thing? Is absolutely essential: who said that it "
            "could wait? Below: Nuremberg, 1947, and a lens.")
def plate(c):
    box(c, 1.29, 0.12, 4.0, 2.84, fill=PAPER, width=1.2)
    for text, x0, x1, y, question, side in TICKETS:
        edge = x0 if side < 0 else x1
        c.segment((edge, y), (0.98 if side < 0 else 4.31, y), color="muted", width=1.0)
        box(c, x0, y - 0.18, x1, y + 0.18, fill="white", color="series5", width=1.6)
        c.circle((edge - side * 0.07, y), 0.025, color="series5", width=0.8, fill=tint("series5", 0.6))
        mid(c, (x0 + x1) / 2, y, text, size="small")
        mid(c, 0.49 if side < 0 else 4.8, y, question)
    mid(c, 2.4, 0.42, "Nuremberg, 1947", color="muted")
    lens(c, 3.42, 0.5, 0.14, 0.17, fill="white")

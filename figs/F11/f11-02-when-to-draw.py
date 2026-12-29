"""F11, Chapter 2, fig:when-to-draw. Three questions before a lot."""

from _f11_02 import CODE, STONE, bowl, box, mid, w, words  # noqa: F401
from bhb.figlib import figure

ASKS = [(2.72, ("Can more places be", "found in time?"), "yes", ("find them, and", "nobody has to choose")),
        (1.76, ("Do reasons that all can", "accept settle it?"), "yes", ("use them: urgency,", "or whether it will work")),
        (0.8, ("Can everybody check", "how the lot is held?"), "no", ("open the doors first,", "then ask again"))]


@figure("f11-02-when-to-draw", size=(w(1), 3.55), aspect="equal",
        alt="A path with three questions from top to bottom. First: can more places be found in time? Yes leads right: "
            "find them, and nobody has to choose. No leads down. Second: do reasons that all can accept settle it? Yes "
            "leads right: use them, urgency, or whether it will work. No leads down. Third: can everybody check how the "
            "lot is held? No leads right: open the doors first, then ask again. Yes leads down to a bowl with slips and "
            "the word draw.")
def when_to_draw(c):
    x0, x1 = 0.7, 2.7
    for k, (y, ask, side, end) in enumerate(ASKS):
        y += 0.42
        c.rounded_rect(x0, y - 0.24, x1, y + 0.24, 0.08, color="ink", width=1.1, fill="white")
        mid(c, (x0 + x1) / 2, y, ask)
        c.circle((x0 - 0.3, y), 0.13, color="ink", width=1.0, fill=STONE)
        mid(c, x0 - 0.3, y, str(k + 1))
        c.segment((x1 + 0.03, y), (3.42, y), color="ink", width=1.3, arrow="->")
        mid(c, 3.02, y + 0.12, side)
        box(c, 3.46, y - 0.24, 5.27, y + 0.24, fill=STONE, color="muted", width=0.8)
        mid(c, 4.365, y, end)
        bottom = y - 0.24
        c.segment((1.7, bottom - 0.03), (1.7, bottom - (0.45 if k < 2 else 0.3)), color="ink", width=1.3, arrow="->")
        words(c, 1.76, bottom - (0.22 if k < 2 else 0.15), "no" if side == "yes" else "yes")
    bowl(c, 1.7, 0.42, 0.95)
    words(c, 2.22, 0.36, "draw")

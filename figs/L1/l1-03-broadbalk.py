"""L1, Chapter 3, fig:l1-03-broadbalk (05-the-shortest-supply.md). Mean grain of wheat, 1985 to 1990, on five strips of Broadbalk (Poulton et al. 2024), in tonnes for each hectare."""

from _l1_03 import CODE, LINE, frame, rect, w  # noqa: F401
from bhb.figlib import figure, tint

STRIPS = [(1.18, ["nothing"]), (1.30, ["P, K, Mg", "without N"]), (2.79, ["N"]), (4.10, ["N, P"]), (5.54, ["N, P, K"])]


@figure("l1-03-broadbalk", size=(w(0.95), 3.0), aspect="auto",
        alt="A bar chart of the grain harvest in tonnes for each hectare, from 0 to 6, for five strips of the Broadbalk field. Nothing added: 1.18. Phosphorus, potassium and magnesium without "
            "nitrogen: 1.30. Nitrogen: 2.79. Nitrogen and phosphorus: 4.10. Nitrogen, phosphorus and potassium: 5.54. The first two bars are almost equal, and each later bar is much taller "
            "than the one before.")
def broadbalk(c):
    frame(c, (0, 5), (0, 6), "", "grain (tonnes for each hectare)", yticks=(0, 1, 2, 3, 4, 5, 6))
    for k, (y, names) in enumerate(STRIPS):
        x = k + 0.5
        rect(c, x - 0.31, 0, x + 0.31, y, fill=tint("accent", 0.35) if names[0][0] == "N" else tint("ink", 0.75), color="ink", width=0.8)
        c.text((x, y), f"{y:.2f}", pos="above", gap=2)
        for j, one in enumerate(names):
            c.text((x, 0), "\\strut " + one, pos="below", gap=4 + 72 * LINE * j)

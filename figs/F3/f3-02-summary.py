"""F3, Chapter 2, fig:summary. The ladder of drawings in one picture, on ethanol: the molecular formula, the
condensed line, the skeletal frame, a ball-and-stick model and a space-filling model. Left to right a drawing shows
fewer atom letters and more of the shape. The models are drawn at true size with bhb.figlib.mol.
"""

from _f3_02 import w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM


@figure("f3-02-summary", size=(w(1), 2.1),
        alt="Ethanol drawn five ways in a row, under a long arrow. First, the molecular formula C2H6O. Second, the"
            " condensed line CH3CH2OH. Third, the skeletal frame, a short bent line with OH. Fourth, a ball-and-stick"
            " model. Fifth, a space-filling model of overlapping balls. The arrow above the row is labelled: fewer"
            " letters, more of the shape.")
def summary(c):
    xs = [0.0, 1.25 * NM, 2.5 * NM, 3.6 * NM, 4.7 * NM]
    c.label((xs[0], 0.0), r"\mathrm{C_2H_6O}", pos="center", size="footnotesize")
    c.label((xs[1], 0.0), r"\mathrm{CH_3CH_2OH}", pos="center", size="footnotesize")
    mol.structure(c, "ethanol", at=(xs[2] - 0.13 * NM, 0.0))
    mol.balls(c, "ethanol", at=(xs[3], 0.0), sticks=True, letters=True)
    mol.balls(c, "ethanol", at=(xs[4], 0.0), letters=True)
    labels = ["molecular", "condensed", "skeletal", "ball and stick", "space-filling"]
    for x, lab in zip(xs, labels, strict=True):
        c.text((x, -0.5 * NM), lab, pos="below", size="footnotesize")
    c.arrow((xs[0] - 0.2 * NM, 0.75 * NM), (xs[4] + 0.3 * NM, 0.75 * NM), color="muted", width=1.0)
    c.text(((xs[0] + xs[4]) / 2, 0.82 * NM), "fewer letters, more of the shape", pos="above", size="footnotesize",
           color="mutedtext")

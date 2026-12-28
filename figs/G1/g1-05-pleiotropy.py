"""G1, Chapter 5, fig:pleiotropy. One gene with many effects. The single pea gene that Mendel watched for flower

colour also sets the colour of the seed coat and puts a dark spot in the leaf axil. One gene, one allele, several
traits at once: that is pleiotropy [@griffiths2020].
"""

from _g1_05 import CODE, tag, w  # noqa: F401
from bhb.figlib import figure

EFFECTS = ["purple flowers", "grey seed coat", "dark leaf-axil spot"]


@figure("g1-05-pleiotropy", size=(w(0.85), 2.3), aspect="equal",
        alt="On the left, one gene drawn as a small tag labelled one gene. Three arrows fan out from it to the right,"
            " each ending at a label: purple flowers, grey seed coat, and dark leaf-axil spot. One gene reaches three"
            " traits at once.")
def pleiotropy(c):
    gx, gy = 1.6, 3.0
    tag(c, gx, gy, s=0.42)
    c.text((gx, gy - 0.9), "one gene", pos="center", size="footnotesize")
    ys = [4.4, 3.0, 1.6]
    for y, label in zip(ys, EFFECTS):
        c.arrow((gx + 0.7, gy), (5.0, y), color="muted", width=0.9)
        c.text((5.1, y), label, pos="right", size="footnotesize", color="mutedtext")

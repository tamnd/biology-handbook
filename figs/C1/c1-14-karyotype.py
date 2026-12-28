"""C1, Chapter 14, fig:karyotype. The 46 human chromosomes sorted into 23 matched pairs. Our own drawing.

The relative lengths of the chromosomes are to scale (CHROM_MBP, base pairs from Ensembl GRCh38). Within each pair one
member is drawn in the mother's shade and one in the father's, to foreshadow the homologue idea. The two members of a
pair match in length and in the pattern of bands.
"""

from bhb.figlib import figure
from _c1_14 import CODE, karyotype, w  # noqa: F401

ALT = ("Forty-six human chromosomes sorted into 23 numbered pairs by size. The two members of each pair have the same"
       " length and the same pattern of bands. The last pair, the sex chromosomes, is a large X beside a small Y.")


@figure("c1-14-karyotype", size=(w(0.85), 3.4), alt=ALT)
def fig(c):
    karyotype(c, w(0.85), 3.4)

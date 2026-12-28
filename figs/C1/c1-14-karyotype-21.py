"""C1, Chapter 14, fig:karyotype-21. A karyotype with three copies of chromosome 21 (trisomy 21). Our own drawing.

Laid out like fig:karyotype, with the relative lengths to scale. Every position holds a normal pair except position
21, which holds three chromosomes, circled in the accent. The prevalence (about one birth in 707, mai2019) is in the
caption, not drawn.
"""

from bhb.figlib import figure
from _c1_14 import CODE, karyotype, w  # noqa: F401

ALT = ("A karyotype laid out like the one earlier in the chapter, 22 numbered pairs and the sex chromosomes. Every"
       " position holds two chromosomes except position 21, which holds three. The three at position 21 are circled.")


@figure("c1-14-karyotype-21", size=(w(0.7), 3.4), alt=ALT)
def fig(c):
    karyotype(c, w(0.7), 3.4, trisomy21=True)

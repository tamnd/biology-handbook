---
title: Reading an ordered ascus
---

The bread mould *Neurospora crassa* gives the geneticist a rare gift. Its ascus is long and narrow, a tube only as wide as a spore. The spindle of the first meiotic division lies along the tube, so the two products of that division cannot pass each other: one stays at the top, one at the bottom. The second division and the final mitosis also run along the tube. The upshot is that the eight spores come to lie in a single file, and their order along the tube is a direct record of which product went where at each division. Benjamin Dodge brought *Neurospora* into the laboratory for exactly this reason, and Carl Lindegren worked out how to read the file [@dodge1927; @lindegren1933].

::: definition def:g1-10-ordered-tetrad (Ordered tetrad)
An **ordered tetrad** is a [[tetrad]] whose cells keep, in their physical arrangement, the order in which the divisions of [[meiosis]] placed them. In an ordered ascus such as that of *Neurospora* the spores lie in a file, so the position of a spore tells you which pole it came from at the first division and at the second. An unordered tetrad, treated in @sec:unordered-tetrads-in-yeast, loses this arrangement.
:::

Consider a cross between a strain with dark spores and one with light spores, a difference of one gene with alleles that we write $A$ (dark) and $a$ (light). The meiosis starts from a cell carrying one of each. The question is where, along the file of eight, the dark and the light spores fall. The answer has only two shapes, and which one appears tells you something about the gene.

Take the simple case first, with no crossing-over between the gene and its [[centromere>]]. The two alleles are then carried to opposite poles at the first division, riding with their centromeres: $A$ to one end, $a$ to the other. The second division and the mitosis only copy what is already separated. So the file reads four dark then four light, a block of each. The two alleles have been pulled apart at the first division.

::: definition def:g1-10-first-division-segregation (First-division segregation)
**First-division segregation** is the outcome in which the two alleles of a gene are separated at the first meiotic division. In an [[ordered-tetrad]] it gives a four-and-four pattern: the file reads four spores of one allele then four of the other (or the reverse). It happens when no [[crossing-over]] falls between the gene and its [[centromere>]], so the alleles travel to opposite poles with their centromeres at the first division.
:::

Now let a single crossover fall between the gene and its centromere. [[crossing-over]], from Volume C1, swaps segments between the two homologues at the stage when they are paired. A crossover between gene and centromere puts one $A$ and one $a$ on the two chromatids that still share a centromere. At the first division the centromeres separate, but each now carries both an $A$ chromatid and an $a$ chromatid, so neither allele is yet on its own. Only at the second division, when the centromeres split and the chromatids part, do $A$ and $a$ finally separate. The file then reads in an alternating or interleaved pattern, such as two dark, two light, two dark, two light, rather than a clean block.

::: definition def:g1-10-second-division-segregation (Second-division segregation)
**Second-division segregation** is the outcome in which the two alleles of a gene are not separated until the second meiotic division. In an [[ordered-tetrad]] it gives a pattern other than four-and-four, such as two-two-two-two or two-four-two: the alleles are interleaved along the file. It happens when a [[crossing-over]] event falls between the gene and its [[centromere>]], so the two alleles are still together on one centromere's chromatids after the first division.
:::

The two patterns are drawn in @fig:g1-10-ordered-ascus.

::: figure fig:g1-10-ordered-ascus {fig=g1-10-ordered-ascus width=1 alt="Two rows, each showing a cause on the left and the resulting ordered ascus on the right. Top row: a pair of homologous chromosomes with their centromeres marked, carrying alleles A and a, with no crossover between gene and centromere; an arrow leads to a horizontal ascus whose eight spores read, left to right, four dark then four light. This row is labelled first-division segregation, four and four. Bottom row: the same chromosome pair, but now a crossover, drawn as an X, falls between the gene and the centromere; an arrow leads to a horizontal ascus whose eight spores read two dark, two light, two dark, two light. This row is labelled second-division segregation, two-two-two-two."}
Reading an ordered ascus of *Neurospora*. With no crossover between the gene and its centromere (top), the alleles separate at the first division and the file reads four and four. With a crossover between gene and centromere (bottom), the alleles do not separate until the second division, and the file reads in an interleaved pattern. The arrangement of the spores reports the timing of segregation.
:::

The rule to carry away is short: a four-and-four file means the alleles split at the first division, and any other file means they split at the second. Because the second-division pattern needs a crossover between the gene and the centromere, the fraction of asci that show it is a measure of how often that crossover happens, which is a measure of distance. The next section turns the count into a number.

::: evidence ev:g1-10-ordered-reading (Does the order of the spores record the timing of segregation?)
*Question.* In *Neurospora* the eight spores lie in a fixed file. Does their arrangement report at which division the two alleles of a gene separated, or is the order an accident of how the spores settle?

*Method.* Lindegren crossed strains differing at a single gene, dissected each ascus, and recorded the allele of every spore in order along the file. He tabulated the patterns across many asci and compared their frequencies for genes known to lie at different distances from their centromeres [@lindegren1933].

*Observation.* The files did not take every possible arrangement at random. They fell into two groups: a four-and-four block, and a small set of interleaved patterns. For a gene close to its centromere the block pattern dominated; for a gene further out the interleaved patterns were commoner.

*Result.* The block pattern is what first-division separation must give when the spindle keeps the products in order, and the interleaved patterns are what a crossover between gene and centromere must give. Their relative frequencies tracked the gene's distance from the centromere, as a crossover model predicts [@lindegren1933].

*Rules out.* It rules out the idea that the order is an accident of settling, because a random order would mix the two alleles in no fixed way and would not vary with the gene's distance from its centromere. The patterns are the few that the two divisions of meiosis allow, in the proportions a crossover model sets.

*Open.* Reading the file fixes the timing of segregation, but it does not by itself give the mechanism of the crossover or prove it is reciprocal. @sec:gene-conversion shows one case where the simple two-to-two expectation fails, and Volume G9 treats the molecular event.
:::

::: check chk:g1-10-two-patterns
An ordered ascus reads, from top to bottom, dark dark dark dark light light light light. Did the two alleles separate at the first or the second meiotic division? What does this tell you about crossing-over between the gene and its centromere?
:::

::: check chk:g1-10-sds-cause
Another ascus reads dark dark light light dark dark light light. Name the pattern of segregation, and explain the event during meiosis that produced it.
:::

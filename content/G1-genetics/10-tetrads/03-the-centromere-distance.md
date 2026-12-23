---
title: The centromere distance
---

A crossover between a gene and its centromere is what turns first-division segregation into [[second-division-segregation]]. The further the gene sits from its centromere, the more room there is for such a crossover, and so the more often a meiosis shows the second-division pattern. This is the same logic that measures distance between two genes from how often they recombine, which Chapter 8 develops as [[genetic-map|linkage mapping]]. Here one of the two points is not a second gene but the centromere itself, and the ordered ascus lets us count the crossovers directly.

Count a large number of asci from the cross and sort each into first-division or second-division segregation by its spore file. Let the fraction showing second-division segregation be the second-division frequency. A naive guess would set the distance equal to that frequency, but that doubles the true value, and the reason is worth seeing.

Look back at a second-division ascus. A single crossover involves only two of the four chromatids present at the time. The other two chromatids are not touched, and the spores they give are of the parental, first-division kind. So in every second-division ascus only half of the four products are recombinant for the gene-to-centromere interval. A crossover is a per-chromatid event, but the ascus is scored whole. To recover the frequency of crossing-over per chromatid, which is what a map distance counts, the second-division frequency must be halved.

::: principle prin:g1-10-centromere-distance (The centromere distance) {scope="a single gene scored in ordered asci, as in Neurospora, where first-division and second-division segregation can be told apart" evidence=ev:g1-10-ordered-reading}
The distance from a gene to its centromere, in [[map-unit|map units]], is

$$ d = \frac{1}{2} \times \frac{\text{number of second-division asci}}{\text{total asci}} \times 100. $$

The factor of one half is there because only two of the four chromatids in a second-division ascus are recombinant for the gene-to-centromere interval. One map unit is one per cent recombinant products. The second-division pattern requires a crossover between the gene and the centromere (@sec:reading-an-ordered-ascus, @ev:g1-10-ordered-reading), so its frequency tracks the gene's distance from the centromere, as Lindegren's counts showed [@lindegren1933; @griffiths2020].
:::

::: definition def:g1-10-centromere-distance (Centromere distance)
The **centromere distance** of a gene is the map distance between the gene and its [[centromere>]], found from ordered asci as one half of the [[second-division-segregation]] frequency, in [[map-unit|map units]]. It measures how often a crossover falls between the gene and its centromere, and so places the gene relative to the centromere on a chromosome map.
:::

The arithmetic is short once the asci are counted. The worked illustration below uses round numbers chosen to show the steps; the counts are not from a real cross.

::: example ex:g1-10-compute-distance (Computing a centromere distance)
Suppose 100 asci are scored for the dark-spore gene and sorted by their files. 70 show the four-and-four block of first-division segregation, and 30 show an interleaved, second-division pattern. The second-division frequency is $30/100 = 0.30$.

Halve it, because only two of the four spores in each second-division ascus are recombinant for the gene-to-centromere interval: $0.30 / 2 = 0.15$. As a percentage this is 15, so the gene lies 15 map units from its centromere.

Written as one line, $d = \tfrac{1}{2} \times \tfrac{30}{100} \times 100 = 15$ map units. @fig:g1-10-centromere-distance lays the count and the arithmetic out together.
:::

::: figure fig:g1-10-centromere-distance {fig=g1-10-centromere-distance width=1 alt="At the top, a bar of 100 asci split into two parts: a wide part of 70 labelled first-division segregation, four and four, and a narrower part of 30 labelled second-division segregation, interleaved. Below the bar, a line of arithmetic reads: distance equals one half times thirty over one hundred times one hundred, equals 15 map units. A small note states that the counts are a worked illustration, not data from a real cross."}
A worked illustration of a centromere distance. Of 100 scored asci, 30 show second-division segregation. Half of that fraction, expressed as a percentage, gives 15 map units from gene to centromere. The counts here are chosen to show the steps and are not from a real cross.
:::

The centromere distance places a gene relative to a fixed landmark on its chromosome, the centromere, using only single-gene crosses. It is a measurement that ordered asci make possible and that a crowd of scattered spores cannot give, because the crowd cannot tell a first-division product from a second-division one. Yeast asci are not ordered, so this particular reading is lost; but as the next section shows, a different sorting of the four products still measures linkage and distance between two genes.

::: check chk:g1-10-why-half
In the centromere-distance formula, why is the second-division frequency multiplied by one half? Refer to how many of the four chromatids a single crossover involves.
:::

::: check chk:g1-10-compute
In a cross scored in *Neurospora*, 120 asci show first-division segregation and 80 show second-division segregation for a gene. How far is the gene from its centromere, in map units?
:::

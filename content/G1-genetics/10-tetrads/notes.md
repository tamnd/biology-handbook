---
title: Notes
---

## Talk about it

1. A crowd of offspring gives a clean Mendelian ratio, yet it hides each single meiosis. What does holding the four products of one meiosis together let you see that the ratio by itself cannot?
2. The centromere-distance formula carries a factor of one half, but the yeast recombination formula weights a tetratype by one half too. Are these the same one half, or two different ones? Trace where each comes from.
3. *Neurospora* keeps its spores in order and yeast does not. If you could choose, which measurement would you give up, and which keep? What question decides it?
4. A six-to-two ascus breaks Mendel's law of segregation for one meiosis, yet the law holds across a crowd. How can both be true at once?
5. One thing to picture: the eight spores of a *Neurospora* ascus are a single meiosis frozen in a tube, in the order it happened. Describe what you would read off the file, spore by spore, from top to bottom.

## History

Tetrad analysis grew from the choice of the right organism. Bernard Dodge, a mycologist, brought the bread mould *Neurospora* into the laboratory in the 1920s because its ordered asci were so well suited to following inheritance, and he worked out how to cross it [@dodge1927]. Carl Lindegren then read the ordered asci as a record of segregation, and saw that the frequency of the second-division pattern measures the distance from a gene to its centromere [@lindegren1933]. Between them they turned a mould into an instrument.

The unordered-tetrad method for yeast was put on a firm footing by David Perkins in 1953. He set out how to tell linkage from the counts of parental ditype, non-parental ditype and tetratype, and how to turn those counts into a map distance with a correction for the double crossovers they hide [@perkins1953].

Gene conversion was first set out by Mary Mitchell in 1955. Crossing *Neurospora* strains with different mutant alleles of the pyridoxine gene, she found asci whose ratios departed from four-and-four while the flanking markers stayed normal, which only the copying of one allele over another could explain [@mitchell1955]. Her finding showed that segregation, exact on average, rests on a physical process that can miscopy.

## The Perkins correction

The uncorrected recombination frequency from yeast tetrads, $(\text{NPD} + \tfrac{1}{2}\text{TT})/\text{total}$, counts only the recombinant spores that can be seen. It understates the true map distance, because double crossovers between the two genes can return chromatids to a parental appearance and so go uncounted. Perkins gave a formula that adds them back [@perkins1953]:

$$ d = 100 \times \frac{\tfrac{1}{2}\text{TT} + 3\,\text{NPD}}{\text{total}}. $$

The non-parental ditypes are weighted by three because each one marks a four-strand double crossover, which stands for more exchange than its two recombinant spore-types reveal. When non-parental ditypes are rare, as they are for closely linked genes, the correction is small and the two formulas nearly agree. Exercise @exr:g1-10-perkins works a case through.

## Where the idea is used

Tetrad analysis is the backbone of genetics in fungi, where it maps genes to centromeres and to one another, and it was the first method to show gene conversion. The three tetrad classes and the linkage test carry straight into Chapter 8, which maps genes by their recombination in organisms that do not package their meioses in a sac; the tetrad is the same recombination seen one meiosis at a time.

Gene conversion opened a line that runs into Volume G9. The departures from a two-to-two ratio are the visible end of the molecular events of recombination, in which a strand of one chromatid is repaired using the other as a template. That mechanism, and how it links conversion to crossing-over, is treated there; this chapter supplies only the sighting.

The method also reaches back to Volume C1. The four products, the two divisions, the centromere that the spindle pulls, and the crossover between paired homologues are all the meiosis of that volume, now read not as cell machinery but as the source of a count.

## Other books

A clear modern account of tetrad analysis, the centromere distance and the yeast tetrad classes, with the formulae worked in full, is in Griffiths and others, *Introduction to Genetic Analysis* [@griffiths2020].

## The main papers

- Dodge, on *Neurospora* as a laboratory organism with ordered asci (1927) [@dodge1927].
- Lindegren, reading ordered asci for segregation and centromere distance (1933) [@lindegren1933].
- Perkins, "The detection of linkage in tetrad analysis" (1953) [@perkins1953].
- Mitchell, "Aberrant recombination of pyridoxine mutants of *Neurospora*" (1955), gene conversion [@mitchell1955].

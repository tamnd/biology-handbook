---
title: Recombination within a gene
---

Now take two mutations that the complementation test puts in one cistron, say two mutants both in rIIA. They fail to complement, so they have broken the same gene. The finer question is whether they have broken it at the same place or at two different places. For a long time a gene was pictured as a point, a bead on the string of the chromosome, with no inside and no parts. If that were so, two mutations in one gene would be two changes at one point, and nothing could ever separate them. Benzer tested this by recombination.

Recombination is the swapping of parts between two chromosomes, which you met in Chapter 4 between genes that lie on one chromosome. Two genes far apart recombine often; two close together recombine rarely, in proportion to the distance between them. Benzer asked whether recombination also works inside a single gene. He crossed two rIIA mutants by infecting strain B, where both mutants grow, with both at once. Inside the cell the two phage genomes can cross over. If the two mutations sit at two different places in the gene, a crossover between those two places builds one genome that carries neither mutation, a whole wild-type copy, and a reciprocal genome that carries both. @fig:g1-07-intragenic-recombination draws the crossover.

::: figure fig:g1-07-intragenic-recombination {fig=g1-07-intragenic-recombination width=0.86 alt="At the top, two long bars for the two parent genomes, one above the other, each showing the one gene as a region with two marked sites inside it, site one nearer the left and site two nearer the right. The upper bar has a cross at site one and a whole site two; the lower bar has a whole site one and a cross at site two. An X between the bars, drawn between the two sites, marks a crossover. An arrow leads down to the two products. The first product is a single bar with a cross at both sites, labelled double mutant. The second product is a single bar with both sites whole, labelled wild type, with a tick. An arrow from it leads down to a small dish of strain K-12 with lambda that shows one plaque, labelled only the wild-type recombinant grows here."}
Recombination between two mutant sites in one gene. The two parent genomes carry the two mutations at two different places inside the one gene. A crossover between the two places makes a wild-type genome, whole at both places, and a double-mutant genome, broken at both. Plated on K-12(λ), only the wild-type recombinant grows, so a count of its plaques measures how often the crossover happened, and so how far apart the two sites lie.
:::

The wild-type recombinant is the one phage in the whole brood that can grow on K-12(λ), and the two-strain trick finds it. Grow the cross on strain B, then plate the offspring on both strains. The plaques on B count all the offspring; the few plaques on K-12(λ) count the wild-type recombinants. The fraction of recombinants, doubled to allow for the double mutants that are made at the same rate but cannot be seen, is the recombination frequency between the two sites. The experiment has a sharp prediction. If the two mutations are at two different places, wild-type recombinants appear, and the farther apart the places, the more of them. If the two mutations are at the same place, no crossover between them is possible, and no wild-type recombinant can form at all.

::: evidence ev:g1-07-intragenic-recombination (Can two mutations in one gene recombine to give a wild-type copy?)
*Question.* Two mutations fall in one cistron, rIIA, by the complementation test. Are they two changes at one point, which can never be separated, or two changes at two places, which recombination can put back together into a whole gene?

*Method.* Infect strain B with both mutants at once, so the two genomes can cross over. Plate the offspring on strain B to count them all, and on strain K-12(λ) to count the wild-type recombinants, which are the only offspring that grow there [@benzer1955]. Double the recombinant fraction to allow for the unseen double mutants.

*Control.* Infect with each mutant on its own and plate on K-12(λ). This counts the few wild-type phage that arise by a mutation turning back, the reversion background, which is always present and must be subtracted.

*Result.* For most pairs of rIIA mutants, wild-type plaques appear on K-12(λ) well above the reversion background. The numbers below are a worked illustration in the style of Benzer's counts, not his figures: a cross giving 200 million offspring on strain B yields about 100 thousand wild-type plaques on K-12(λ). Doubling the fraction gives a recombination frequency near 0.1 per cent. Other pairs give larger or smaller frequencies, and a few pairs give no plaques above the background.

*Rules out.* It rules out the gene as a point. Two mutations in one gene can recombine to make a whole, working copy, so the gene has an inside with separable places. The pairs that give no recombinants above the background are the ones whose two mutations sit at the same place.

*Open.* The single cross does not yet give the order of the places, nor how a frequency turns into a distance. The next section builds the map from many such crosses.
:::

The result settles the old picture. A gene is not a point. Two mutations in one gene, at two places in it, recombine to rebuild a whole gene, exactly as two genes on one chromosome recombine, only far more rarely because the distance inside a gene is so small. This is recombination within a gene.

::: definition def:intragenic-recombination (Intragenic recombination)
**Intragenic recombination** is recombination between two mutant sites that lie within a single gene. A crossover between the two sites rebuilds a whole, wild-type copy of the gene from two mutant copies. Because the sites inside a gene lie close together, the recombinant is rare, but Benzer's selective system counts it. Intragenic recombination shows that a gene is not a point but a line of sites that can be separated and put in order.
:::

::: check chk:g1-07-wildtype-recombinant
Two mutants, both in rIIA, are crossed by infecting strain B with both. Explain, with a crossover, how the cross can make a phage that carries a whole, wild-type copy of the gene. Why does that phage, and only that phage, grow on K-12(λ)?
:::

::: check chk:g1-07-same-site
Two rIIA mutations give no wild-type plaques on K-12(λ) above the reversion background. What does this say about where the two mutations lie? Why can no crossover rescue them?
:::

::: check chk:g1-07-gene-is-line
What does intragenic recombination show about the old picture of a gene as a point? State in one sentence what a gene is, in the light of this result.
:::

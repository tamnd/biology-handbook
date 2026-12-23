---
title: Unordered tetrads in yeast
---

Brewer's yeast, *Saccharomyces cerevisiae*, also holds the four products of a meiosis in one ascus, but its ascus is a round sac, not a tube. The spindle is not held to an axis, so the four spores lie loose and in no fixed order. An unordered tetrad like this cannot report the timing of segregation, so the centromere distance of @sec:the-centromere-distance is out of reach. What it can still do is far from nothing. Follow two genes at once, and the make-up of the four spores sorts every tetrad into one of three kinds, and those three counts measure whether the genes are linked and how far apart they lie.

Take a cross between a parent carrying alleles $A$ and $B$ and a parent carrying $a$ and $b$. Each tetrad has four spores. Score all four for both genes, and the tetrad must fall into one of three classes by the genotypes it contains.

::: definition def:g1-10-parental-ditype (Parental ditype)
A **parental ditype**, written PD, is a [[tetrad]] whose four spores show only the two parental genotypes, two of each. From the cross $AB \times ab$ a parental ditype holds two $AB$ spores and two $ab$ spores. It contains no [[recombinant>]] spore: every spore carries one of the two combinations the parents brought in.
:::

::: definition def:g1-10-non-parental-ditype (Non-parental ditype)
A **non-parental ditype**, written NPD, is a [[tetrad]] whose four spores show only the two recombinant genotypes, two of each. From the cross $AB \times ab$ a non-parental ditype holds two $Ab$ spores and two $aB$ spores. Every spore is a [[recombinant>]]: the parental combinations are absent.
:::

::: definition def:g1-10-tetratype (Tetratype)
A **tetratype**, written TT, is a [[tetrad]] whose four spores show all four genotypes, one of each. From the cross $AB \times ab$ a tetratype holds one $AB$, one $ab$, one $Ab$ and one $aB$ spore. Half its spores are parental and half are [[recombinant>]].
:::

The three classes are drawn in @fig:g1-10-yeast-tetrads. Which of them a cross produces, and in what proportions, depends on whether the two genes lie on different chromosomes or on the same one, and if the same, how far apart.

::: figure fig:g1-10-yeast-tetrads {fig=g1-10-yeast-tetrads width=1 alt="Three round sacs side by side, each holding four spores, from the cross A B by a b. The first sac, labelled parental ditype PD, holds two spores marked A B and two marked a b. The second, labelled non-parental ditype NPD, holds two spores marked A b and two marked a B. The third, labelled tetratype TT, holds one spore each of A B, a b, A b and a B. A small legend states that a filled dot is the capital allele and an open dot the small allele, with gene A shown above gene B in each spore."}
The three classes of unordered tetrad from a two-gene cross. A parental ditype holds only the two parental genotypes; a non-parental ditype holds only the two recombinant genotypes; a tetratype holds all four. Counting the three classes over many tetrads measures the linkage of the two genes.
:::

The test for linkage rests on the non-parental ditype. If the two genes sit on different chromosomes, they assort independently, and the two parental and two recombinant arrangements are made equally often; parental ditypes and non-parental ditypes then come out in equal numbers. If the genes are linked, a non-parental ditype needs a crossover to involve all four chromatids, a double event that is rare, while a parental ditype needs no crossover at all. So linkage shows itself as a large excess of parental over non-parental ditypes.

::: principle prin:g1-10-linkage-test (Telling linkage from tetrad classes) {scope="two genes followed through unordered tetrads, as in yeast, from a cross of the form AB by ab"}
Count the parental ditypes (PD) and the non-parental ditypes (NPD) across many tetrads.

- If PD and NPD are about equal, the two genes are unlinked: they lie on different chromosomes, or so far apart on one that they assort as if independent.
- If PD greatly outnumber NPD, the two genes are linked.

On independent assortment the parental and recombinant arrangements are equally likely, so PD equals NPD. A non-parental ditype from linked genes requires a crossover between all four chromatids, which is much rarer than the no-crossover parental ditype; Perkins set out this test and its use [@perkins1953].
:::

When the genes are linked, the same three counts give a distance. Half the spores of a tetratype are recombinant, and all the spores of a non-parental ditype are, so the fraction of recombinant spores overall, the [[recombination-frequency>]], follows at once.

::: example ex:g1-10-yeast-distance (Scoring yeast tetrads for linkage and distance)
A cross $AB \times ab$ gives 100 tetrads: 70 parental ditype, 5 non-parental ditype, 25 tetratype. (The counts are a worked illustration.)

Linkage first. Parental ditypes far outnumber non-parental, 70 against 5, so the two genes are linked.

Distance next. Each non-parental ditype is four recombinant spores; each tetratype is two. The recombination frequency is the recombinant spores over all spores:

$$ \text{RF} = \frac{\text{NPD} + \tfrac{1}{2}\,\text{TT}}{\text{total}} = \frac{5 + \tfrac{1}{2}(25)}{100} = \frac{17.5}{100} = 0.175. $$

So the genes lie about 17.5 [[map-unit>|map units]] apart. A correction for the double crossovers hidden inside the ditype classes, due to Perkins, is given in the notes.
:::

Yeast tetrads thus do for two genes what the ordered ascus did for one gene and its centromere: they turn the output of single meioses into a distance. The difference is only in what the sac preserves. The tube of *Neurospora* keeps the order and so reads the timing of segregation; the round sac of yeast keeps the grouping and so reads the recombinant fraction directly from whole tetrads. Both are readings no crowd of scattered spores could give.

::: check chk:g1-10-three-classes
From the cross $AB \times ab$, write out the spore genotypes of a parental ditype, a non-parental ditype and a tetratype. Which spores in each are recombinant?
:::

::: check chk:g1-10-linkage-call
A yeast cross gives 82 parental ditypes, 4 non-parental ditypes and 14 tetratypes. Are the two genes linked? Give the reasoning, then estimate their distance in map units.
:::

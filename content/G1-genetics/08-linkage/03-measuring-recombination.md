---
title: Measuring recombination
---

A crossover between two genes is a chance event. In any one meiosis it either falls between them or it does not. You cannot watch a single meiosis and learn much. But over thousands of them, the share that carries a crossover settles to a steady number, and that number is what you want. It is read straight off a count of offspring, if the cross is set up so that each offspring shows the gamete that made it.

The test cross does exactly that. Cross the dihybrid with a plant that is homozygous recessive for both genes. The recessive parent can give only one kind of gamete, carrying both recessive alleles. So the phenotype of each offspring is set entirely by the gamete from the dihybrid. Each offspring is a gamete made visible. Chapter 2 used the test cross to read a single gene; here it reads two linked genes at once, and every recombinant gamete shows up as a recombinant offspring.

::: definition def:g1-08-recombination-frequency (Recombination frequency)
The **recombination frequency** of two genes is the share of offspring that are recombinant, measured from a test cross of a dihybrid. Write it as
$$ \mathit{RF} = \frac{\text{number of recombinant offspring}}{\text{total number of offspring}}. $$
It is the chance that a crossover falls between the two genes in a meiosis, read off a count. It is the number this chapter turns into a distance.
:::

To use it you first mark the recombinants, which needs the arrangement in the dihybrid, then add them up and divide. The example works a case all the way through. Its counts are a worked illustration, chosen to give round numbers; they are not a real experiment.

::: example ex:g1-08-compute-rf (Computing a recombination frequency)
Two genes of the fruit fly lie on the same chromosome: body colour, with the grey allele $B$ dominant to the black allele $b$, and wing, with the normal allele $V$ dominant to the vestigial allele $v$. A dihybrid in coupling, $BV\,/\,bv$, is grey with normal wings. Test-cross it with a black, vestigial fly, $bv\,/\,bv$. Suppose the cross gives 1000 offspring in these four classes.

| Phenotype | Gamete from dihybrid | Count | Class |
| --- | --- | --- | --- |
| grey, normal | $BV$ | 415 | parental |
| black, vestigial | $bv$ | 405 | parental |
| grey, vestigial | $Bv$ | 92 | recombinant |
| black, normal | $bV$ | 88 | recombinant |

The parent was in coupling, so $BV$ and $bv$ are the parental types and $Bv$ and $bV$ are the recombinants. The recombinants number $92 + 88 = 180$. The recombination frequency is
$$ \mathit{RF} = \frac{180}{1000} = 0.18 = 18\%. $$
Notice the two parental classes are near equal, 415 and 405, and so are the two recombinant classes, 92 and 88. That near-equality is the sign of a clean count, and a warning if it fails badly.
:::

The shape of this count answers the first prediction of the chapter. When two genes sit close together, a crossover almost never falls in the short gap between them. The recombinant classes are then rare, sometimes none at all in a count of hundreds, and the recombination frequency is near zero. Close genes stay coupled; far genes come loose. The frequency grows with the gap, which is the next section's subject.

The second prediction asks for a ceiling, and there is a firm one at one half. @fig:g1-08-rf-vs-distance will show why the curve flattens there, but the reason is short enough to give now. A crossover involves only two of the four chromatids of a pair. So even a meiosis with a crossover between the genes still sends two parental chromatids and two recombinant ones into the gametes. One crossover gives half recombinants, not all. When the genes lie far apart, crossovers between them become so common, and so often double back, that the recombinant and parental gametes come out in equal numbers. The recombination frequency then sits at 50 per cent and climbs no higher.

::: principle prin:g1-08-fifty-ceiling (A recombination frequency never passes one half) {scope="two genes followed through a test cross" evidence=ev:g1-08-sturtevant-map}
A recombination frequency lies between 0 and 50 per cent. It is near 0 for genes so close that a crossover rarely falls between them. It reaches 50 per cent for genes so far apart, or on different chromosomes, that their alleles come out in every combination equally. A measured frequency above 50 per cent means a miscount, not a real result.
:::

A frequency of 50 per cent is the mark of independent assortment. Genes on different chromosomes give it, because they truly assort at random. But genes at opposite ends of one long chromosome give it too, because crossovers between them are so many. So a recombination frequency of one half cannot tell linked-but-distant genes from unlinked ones. Only genes close enough to recombine at less than one half betray their linkage by a count. This is the ceiling the second prediction asked for: not 60 per cent, which is impossible, but 50.

::: figure fig:g1-08-testcross-classes {fig=g1-08-testcross-classes width=0.9 alt="A bar chart with four vertical bars for the four classes of a test cross. From left to right: grey normal at height 415 and black vestigial at height 405 are tall and labelled parental; grey vestigial at height 92 and black normal at height 88 are short and labelled recombinant. The vertical axis is the number of offspring from 0 to 500. A bracket over the two short bars is labelled recombinants, 180 of 1000, recombination frequency 18 per cent. A note reads: a worked illustration, not a real count."}
The four classes of the worked test cross. The two parental classes stand far above the two recombinant ones. The recombinants, 180 out of 1000, give a recombination frequency of 18 per cent. The two parental bars are near equal in height, and so are the two recombinant bars, as a crossover makes each pair together.
:::

::: check chk:g1-08-read-rf
A test cross of a dihybrid in coupling gives 340 parental and 60 recombinant offspring. What is the recombination frequency? Show the division.
:::

::: check chk:g1-08-near-zero
Two genes give a recombination frequency close to zero in a large test cross. What does this say about how far apart they lie on the chromosome? What does a frequency near 50 per cent say?
:::

::: check chk:g1-08-no-sixty
A classmate reports a recombination frequency of 60 per cent. Without seeing the data, you can say the count is wrong. Why? What is the highest value a recombination frequency can take, and what does that value mean?
:::

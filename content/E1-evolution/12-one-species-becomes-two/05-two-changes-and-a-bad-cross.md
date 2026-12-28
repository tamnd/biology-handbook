---
title: Two changes and a bad cross
---

Thale cress (*Arabidopsis thaliana*) is a small weed that grows on walls and in fields over half the world. Seeds from many places are kept in collections, and most plants from different places cross without trouble. But when Kirsten Bomblies and her co-workers made a large set of such crosses, about 2 in 100 went wrong in an odd way [@bomblies2007]. Both parents were healthy. All their young were small, with brown and dying leaves, as if they fought a disease. Yet such plants fell ill in germ-free dishes too.

The parents belong to one species. Each parent is well, and its own line is well. The trouble exists only in the mix. How can selection, which removes what does harm, let such a thing appear?

## The puzzle

Try it with one gene. A species has the genotype $AA$. In one of two separated populations a new allele $a$ comes up. Suppose that the hybrid $Aa$ is ill. Then the first plant with the new allele is also an $Aa$ plant, in the middle of its own population, and it is ill too. The allele is lost at once. To make bad hybrids with one gene, a population would have to cross a valley of ill plants. Chance can carry an allele across a shallow valley in a small population, but hardly across one with heavy losses.

::: principle prin:e1-12-no-valley (No step through a valley) {scope="large populations, where chance has little force" evidence=ev:e1-12-necrosis}
An allele that makes its carriers ill does not spread. So if hybrids of two populations are ill, the harm cannot have been there at any step on the way, in the population where the step was taken.
:::

## Two genes solve it

William Bateson saw the way out in 1909, and Theodosius Dobzhansky and Hermann Muller found it again in the 1930s and after [@orr1996; @dobzhansky1937]. You need two genes, and no harm at any step. Follow the letters in @fig:e1-12-two-genes.

::: mechanism mech:e1-12-two-genes (How two harmless changes make a harmful pair)
1. One species has the genotype $AA\,BB$. Every plant is healthy. The species is split into two populations.
2. In the first population a new allele $a$ appears. Plants with $a$ and $B$ are healthy, so $a$ can spread by selection or by chance. In the end all are $aa\,BB$.
3. In the second population a new allele $b$ appears, at the other gene. Plants with $A$ and $b$ are healthy. In the end all are $AA\,bb$.
4. The two populations meet, and a hybrid is made: $Aa\,Bb$. It carries $a$ and $b$ in one body. This pair has never been together before. No plant has tested it, and no selection has removed it.
5. If the products of $a$ and $b$ do not fit together, the hybrid is ill.

::: figure fig:e1-12-two-genes {fig=e1-12-two-genes width=1 alt="A drawing in four rows. At the top one box with the genotype AA BB, marked healthy. Two arrows lead down to two boxes. In the left column the box changes from AA BB to aa BB, with a wedge as the mark of the new allele a, and the word healthy. In the right column the box changes from AA BB to AA bb, with a disc as the mark of the new allele b, and the word healthy. From both sides arrows lead to one box at the bottom with the genotype Aa Bb. In it a filled wedge and a filled disc that do not fit stand for the alleles a and b, with the words never tested together, hybrid ill."}
Two harmless changes and a bad cross. Each population takes one step, and no plant on either side is ill. Only the hybrid brings the two new alleles into one body. A schematic drawing; the letters stand for any two genes.
:::
:::

Look at the four combinations in a table. Three have been lived in by whole populations. The fourth is new.

| | $B$ | $b$ |
| --- | --- | --- |
| $A$ | the ancestor: healthy | the second population: healthy |
| $a$ | the first population: healthy | only in hybrids: not tested |

A picture may help. Two factories start with the same nut and the same bolt. One changes the thread of the nut to fit a new tool, and its old bolts still hold. The other changes the thread of the bolt, and its old nuts still hold. Then someone takes the new nut from one factory and the new bolt from the other. They do not fit. Nobody made a mistake, and no one planned it.

Such a pair of alleles is called a [[dobzhansky-muller-incompatibility>|Dobzhansky-Muller incompatibility]], and Volume E7 returns to it. The effect of one gene depends on another, so it is a case of [[epistasis]], as in Volume G1.

## Has such a pair been seen?

::: evidence ev:e1-12-necrosis (The two genes behind dying leaves)
*Question.* Why are some hybrids of thale cress ill, when both parents are healthy?

*Method.* The team crossed plants from many places and noted the crosses with ill young. For one such cross they followed the illness through the next generations, to find the genes behind it [@bomblies2007].

*Control.* The parents and most of the other crosses, grown in the same way, had healthy leaves. So the conditions of growth were not the cause.

*Result.* About 2 percent of the crosses gave ill young. In the case that was studied closely, two genes were needed, one from each parent. One of them belongs to the immune system of the plant. The hybrid defends itself against an enemy that is not there.

*Rules out.* It rules out one bad allele that a parent hid, since each parent is healthy and only the pair does harm. It also rules out a germ, because the hybrids fell ill in germ-free dishes as well.

*Open.* Two such populations are not two species. Whether pairs like this start new species, or gather only after the split, has to be asked case by case.
:::

## Why time makes it worse

One more idea follows from the two-gene picture, and it can be counted. Say that the first population has 5 new alleles and the second has 5 others. A hybrid brings each of the 5 together with each of the other 5. That makes $5 \times 5 = 25$ pairs that nobody has tested. Wait until each side has 10 new alleles, and there are 100 pairs. Twice the changes, four times the pairs.

::: example ex:e1-12-pairs (Pairs that were never tested)
Suppose each side has $n = 20$ new alleles, and suppose one pair in a thousand is harmful. The number of new pairs is $n^2$, and the expected number of harmful pairs is
$$ \frac{n^2}{1000} = 0.4. $$
With 40 new alleles on each side it is 1.6. The numbers are made up. What holds in general is the shape: double the changes, and expect four times the trouble.
:::

Allen Orr worked this out with more care. A new allele can also clash with an *old* allele that the other population kept. The result stays: the number of harmful pairs should grow at least as fast as the square of the time [@orr1995]. This is one reason why populations that are apart for a short time still mix well, while old ones do not mix at all. And the clock cannot be turned back. To repair one pair is possible. To repair hundreds is not.

The model does not say *why* the alleles spread. Selection for food, for a warm sea, or against a disease can do it, and so can chance. That is its strength. It explains how harm can come from changes that were each good or neutral.

::: check chk:e1-12-order-of-steps
Both changes could also have come in one population, first $a$ and then $b$, while the other population stays $AA\,BB$. Which step would be a problem? Suppose that $a$ with $b$ is harmful.
:::

::: check chk:e1-12-count-pairs
Two populations have 6 and 8 new alleles, all at different genes. How many pairs of a new allele from one side and a new allele from the other meet in a hybrid for the first time?
:::

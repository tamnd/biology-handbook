---
title: Counting the classes
---

The two-gene cross gave five classes in the ratio one to four to six to four to one. Once you see where those numbers come from, you can write them down for any number of genes, and you can run the argument backwards, from a count of classes to a guess at the number of genes. That is the skill of this section.

Start from what sets the phenotype. Under polygenic inheritance with additive alleles, the phenotype follows only the total number of trait-raising alleles an organism carries. With $n$ genes, each plant has $2n$ alleles for the trait, because it carries two of each gene. The number of trait-raising alleles can be anything from zero to $2n$. That gives $2n + 1$ possible classes, one for each count. Two genes give $2 \times 2 + 1 = 5$ classes, which is what the wheat showed.

How common is each class in the second generation? Cross two first-generation plants, each heterozygous at every gene. Every allele a parent passes on is trait-raising or not with equal chance, like a tossed coin. An offspring collects $2n$ such alleles, so the number of trait-raising alleles it carries follows the same pattern as the number of heads in $2n$ coin tosses. That pattern is the binomial you met in Chapter 3, and its counts are a row of Pascal's triangle: the row with $2n + 1$ numbers. For two genes the row is one, four, six, four, one, out of sixteen. The two end classes, all trait-raising alleles or none, are the rarest, each a share of $(1/4)^n$.

::: principle prin:g1-15-count-classes (The number of classes grows with the number of additive genes) {scope="a trait set by n unlinked additive genes, each gene heterozygous in both parents of the cross"}
A trait set by $n$ unlinked additive genes shows $2n + 1$ phenotypic classes. In the second generation of a cross between the two extreme homozygotes, the classes fall in the ratio of the binomial coefficients of row $2n$ of Pascal's triangle. The class that matches either extreme parent has a share of $(1/4)^n$. More genes mean more classes, finer steps between them, and rarer extremes.
:::

@fig:g1-15-colour-classes draws the rule for one, two and three genes. With one gene there are three bars, with two genes five, with three genes seven. As the number of genes rises, the bars grow more numerous and shorter, the steps between them shrink, and the outline of the bars comes to look like the smooth bell-shaped curve of a quantitative trait. The curve is drawn over the three-gene bars to show how close the match already is.

::: figure fig:g1-15-colour-classes {fig=g1-15-colour-classes width=1 alt="Three bar charts in a row, each showing the second-generation classes for a different number of additive genes. The first, titled one gene, has three bars of heights one, two, one. The second, titled two genes, has five bars of heights one, four, six, four, one. The third, titled three genes, has seven bars of heights one, six, fifteen, twenty, fifteen, six, one, and a smooth bell-shaped curve is drawn over them, closely following the tops of the bars. An arrow along the row and a label read more genes, finer steps, nearer a smooth curve."}
The classes for one, two and three additive genes. The number of bars is $2n + 1$: three, five and seven. The heights are the binomial coefficients, so the middle classes are much more common than the ends. With three genes the smooth bell curve already runs close to the tops of the bars. Add a few more genes and the steps vanish into a continuous range.
:::

The table gathers the rule for the first few numbers of genes.

| Genes, $n$ | Classes, $2n+1$ | Second-generation ratio | Share like one extreme parent |
| --- | --- | --- | --- |
| 1 | 3 | 1 : 2 : 1 | 1/4 |
| 2 | 5 | 1 : 4 : 6 : 4 : 1 | 1/16 |
| 3 | 7 | 1 : 6 : 15 : 20 : 15 : 6 : 1 | 1/64 |
| 4 | 9 | 1 : 8 : 28 : 56 : 70 : 56 : 28 : 8 : 1 | 1/256 |

This answers the first prediction. With two genes setting wheat colour, the second generation shows $2 \times 2 + 1 = 5$ shades, and the share as white as the white grandparent is $(1/4)^2 = 1/16$. You can now also work the other way. If you see a second generation with seven classes, a good first guess is three genes, because $2n + 1 = 7$ gives $n = 3$. If about one plant in sixty-four matches an extreme parent, that too points to three genes, because $(1/4)^n = 1/64$ gives $n = 3$. The two readings should agree, and when they do, you have a count of the genes without ever seeing a gene.

There is a catch worth stating now, because the next section builds on it. The rule gives sharp classes, but real measurements rarely come in sharp classes. Two reasons blur them. First, as the genes grow more numerous, the classes crowd so close that you can no longer tell one shade from the next. Second, the conditions of life shift each plant a little from its class. Either reason by itself, and both together, turn the staircase of classes into the smooth hill of Section 1. The units are still there; the steps are just too small or too smeared to see.

::: check chk:g1-15-predict-classes
A quantitative trait is set by four additive genes. How many phenotypic classes does the second generation of a cross between the two extreme homozygotes show? What share of the offspring is as extreme as one of the parents?
:::

::: check chk:g1-15-count-back
A second generation shows seven clear classes, and about one plant in sixty-four is as extreme as each grandparent. How many additive genes is a good guess for this trait? Show how each number leads to your answer.
:::

::: check chk:g1-15-ratio-row
Write the second-generation ratio for a trait set by three additive genes. Which class is the most common, and why is it more common than the two extreme classes?
:::

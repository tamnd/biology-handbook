---
title: Two traits at once
---

So far you have followed one feature through a cross. A plant has many, and the next question is how two features pass together. Do they travel as a bundle, so that the forms a plant inherits for one feature are tied to those it inherits for another? Or does each feature pass on its own, blind to the rest? Mendel put the question to his peas by following two features at once, and the answer is the second of his laws.

Take seed shape and seed colour together. Let $R$ and $r$ be the alleles of round and wrinkled, as before, and let $Y$ stand for the yellow allele and $y$ for the green, with yellow dominant. Mendel crossed a pure line that was round and yellow, genotype $RRYY$, with a pure line that was wrinkled and green, $rryy$. The whole F1 was round and yellow, genotype $RrYy$: both dominant forms showed, as the law of dominance says they must. The real test came when he let the F1 self-fertilise. A cross that follows two features like this has its own name.

::: definition def:g1-02-dihybrid (Dihybrid)
A **dihybrid** cross is a cross that follows two features at once, between two parents each heterozygous for both, such as $RrYy \times RrYy$. The word also names the double heterozygote itself. Mendel's round-yellow F1, selfed, gives a dihybrid cross.
:::

Everything turns on how the F1 makes its sex cells. The F1 is $RrYy$. By segregation, the $R$ and $r$ part when sex cells form, and so do the $Y$ and $y$. The question is whether the two partings are linked. If seed shape and seed colour pass on their own, then which shape allele a sex cell gets does not change which colour allele it gets. This independence is the law of [[independent-assortment]], the meiosis-level rule you met in Volume C1: different feature pairs are dealt into sex cells independently, like separate coins.

Under independent assortment, the F1 makes four kinds of sex cell in equal numbers: $RY$, $Ry$, $rY$ and $ry$, each one quarter. Each parent of the dihybrid cross does the same. To find all the offspring, draw a Punnett square with the four kinds of sex cell along each edge. @fig:g1-02-dihybrid-square draws the sixteen pairings.

::: figure fig:g1-02-dihybrid-square {fig=g1-02-dihybrid-square width=0.95 alt="A four by four Punnett square. The four sex cells R Y, R y, r Y and r y label the columns, and the same four label the rows. The sixteen inner cells hold the pairings of two parents. The cells are shaded into four groups: nine cells that are round and yellow, three that are round and green, three that are wrinkled and yellow, and one that is wrinkled and green, in the bottom-right corner. A key reads nine round yellow, three round green, three wrinkled yellow, one wrinkled green."}
The dihybrid cross $RrYy \times RrYy$ as a sixteen-cell Punnett square. Grouping the sixteen equally likely offspring by their two forms gives nine round yellow, three round green, three wrinkled yellow and one wrinkled green: the ratio nine to three to three to one.
:::

Count the sixteen cells by what they show. Nine are round and yellow, three are round and green, three are wrinkled and yellow, and one is wrinkled and green. The ratio is nine to three to three to one. Two of the four kinds, round green and wrinkled yellow, are new combinations, present in neither pure-line parent. Independent assortment has shuffled the two features into every pairing, which a bundle could never do.

You do not need to draw sixteen cells each time. Because the two features pass independently, you can treat each on its own and then multiply, which is quicker and shows where the ratio comes from. This is the branch diagram of @fig:g1-02-branch-diagram.

::: figure fig:g1-02-branch-diagram {fig=g1-02-branch-diagram width=0.9 alt="A branching tree read left to right. It starts with seed shape, splitting into two branches: three quarters round and one quarter wrinkled. Each of these splits again by seed colour into three quarters yellow and one quarter green. The four tips multiply the fractions along their branches: round times yellow is nine sixteenths, round times green is three sixteenths, wrinkled times yellow is three sixteenths, wrinkled times green is one sixteenth. The four tips are labelled round yellow, round green, wrinkled yellow, wrinkled green."}
The branch diagram for the same cross. Seed shape on its own gives three quarters round to one quarter wrinkled; seed colour on its own gives three quarters yellow to one quarter green. Multiplying the independent chances along each path gives the four combined fractions, which are the nine to three to three to one.
:::

The branch diagram works because the two features are independent. On its own, seed shape gives three quarters round and one quarter wrinkled, from the monohybrid rule. On its own, seed colour gives three quarters yellow and one quarter green. Independence means you multiply: the chance of round and yellow together is $\tfrac34 \times \tfrac34 = \tfrac{9}{16}$, of round and green $\tfrac34 \times \tfrac14 = \tfrac{3}{16}$, of wrinkled and yellow $\tfrac{3}{16}$, and of wrinkled and green $\tfrac14 \times \tfrac14 = \tfrac{1}{16}$. The four fractions are nine, three, three and one sixteenths, the same ratio as the square. The branch diagram is the faster tool once you trust independence; the square shows why it holds.

Mendel grew this cross and counted, and the counts match.

::: evidence ev:g1-02-dihybrid (Do two features pass together or on their own?)
*Question.* When two features are followed through a cross, do their forms stay bundled as the parents had them, or do they assort independently into every combination?

*Method.* Mendel crossed a pure round-yellow line with a pure wrinkled-green line, grew the F1, let it self-fertilise, and counted the F2 seeds by both features at once [@mendel1866].

*Observation.* Each seed is scored twice, as round or wrinkled and as yellow or green, giving four classes. The counted shares of the four classes are compared with the nine to three to three to one that independent assortment predicts.

*Result.* Of 556 F2 seeds, 315 were round yellow, 108 round green, 101 wrinkled yellow and 32 wrinkled green [@mendel1866]. The ratio is close to nine to three to three to one. The two new combinations, round green and wrinkled yellow, appeared in good numbers.

*Rules out.* It rules out the idea that the parental combinations stay bundled, which would give only round yellow and wrinkled green in the F2. The two features must pass independently. It also confirms that each feature on its own still keeps its three to one.

*Open.* The counts do not show why features assort independently, nor whether every pair of features does. They do not, and later chapters find features that travel together because their alleles sit close on one chromosome. Independent assortment is the rule for features on different chromosome pairs.
:::

How close are Mendel's counts to the predicted ratio?

::: example ex:g1-02-dihybrid-expected (Expected counts for the dihybrid cross)
A nine to three to three to one ratio splits the 556 seeds into sixteen equal parts of $556 / 16 = 34.75$. The four classes expect
$$ 9 \times 34.75 = 313, \quad 3 \times 34.75 = 104, \quad 3 \times 34.75 = 104, \quad 1 \times 34.75 = 35. $$
Mendel counted 315, 108, 101 and 32. Every count lies within a handful of its prediction, the ordinary scatter of chance about a true nine to three to three to one. The two features of the pea assort independently.
:::

With the two laws in hand, segregation and independent assortment, you can now predict the offspring of any cross Mendel could make. A monohybrid cross gives three to one; a dihybrid gives nine to three to three to one; and the Punnett square and the branch diagram let you work out either, and more. The chapter closes by setting these rules beside the scales of heredity and clearing away the wrong ideas the words so easily invite.

::: check chk:g1-02-what-dihybrid
What is a dihybrid cross? Write the genotype of the F1 from a cross of pure round-yellow with pure wrinkled-green, and say why the whole F1 is round and yellow.
:::

::: check chk:g1-02-four-gametes
Using independent assortment, write the four kinds of sex cell an $RrYy$ plant makes, and give the fraction of each. Why are there four kinds and not two?
:::

::: check chk:g1-02-branch-multiply
Use a branch diagram to find the fraction of a dihybrid cross that is wrinkled and green. Show the two fractions you multiply, and say why multiplying is allowed here.
:::

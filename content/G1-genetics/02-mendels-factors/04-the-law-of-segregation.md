---
title: The law of segregation
---

The model of two alleles explains the vanishing of the recessive form at once. To explain its return, and the one in four, you need one more rule: how a plant passes its two alleles to its offspring. Mendel's answer is the heart of the chapter. When a plant makes its sex cells, the two alleles of a pair separate, and each sex cell receives only one of the two. A plant does not hand on its pair whole. It hands on one allele to each sex cell, chosen as if by the toss of a coin.

::: definition def:g1-02-segregation (Segregation)
**Segregation** is the separation of the two alleles of a pair when a plant makes its sex cells, so that each sex cell carries one allele of the pair and not both. The two alleles go into sex cells in equal numbers. This is Mendel's law of segregation.
:::

Segregation is not a guess. Volume C1 showed you the event behind it. When a cell makes sex cells by [[meiosis]], the two members of each chromosome pair are pulled to opposite cells, so each sex cell gets one chromosome of the pair. An allele rides on a chromosome, so the two alleles part with the two chromosomes. Mendel reasoned out the rule from his counts, decades before anyone saw a chromosome. The cell gave his rule its cause only later.

Now follow the alleles through the cross of two F1 plants. This is a cross that tracks a single feature, and it has a name.

::: definition def:g1-02-monohybrid (Monohybrid)
A **monohybrid** cross is a cross that follows a single feature, between two parents that are each heterozygous for it, such as $Rr \times Rr$. The word also names the heterozygous offspring itself. Mendel's F1, grown and crossed with its own kind, gives a monohybrid cross.
:::

Each F1 parent is $Rr$. By segregation, each makes two kinds of sex cell in equal numbers: half carry $R$, half carry $r$. An offspring takes one sex cell from each parent. To see all the ways they can meet, draw a grid with the sex cells of one parent along the top and those of the other down the side. This grid is the Punnett square, and it is the tool you will use for the rest of the volume. @fig:g1-02-punnett draws it.

::: figure fig:g1-02-punnett {fig=g1-02-punnett width=0.7 alt="A two by two grid, a Punnett square. The two sex cells of the father, R and r, label the two columns; the two sex cells of the mother, R and r, label the two rows. The four inner cells hold the pairings: top left R R, top right R r, bottom left R r, bottom right r r. The three round-seeded cells R R, R r and R r are shaded in the accent colour and the one wrinkled cell r r is left pale. A note reads one R R, two R r, one r r, giving three round to one wrinkled."}
The Punnett square for the monohybrid cross $Rr \times Rr$. Each parent gives $R$ or $r$ with equal chance. The four equally likely pairings are one $RR$, two $Rr$ and one $rr$: a genotype ratio of one to two to one, and, since $RR$ and $Rr$ both look round, a phenotype ratio of three round to one wrinkled.
:::

Read the square. The four inner cells are the four equally likely offspring. One is $RR$, two are $Rr$, and one is $rr$. So the genotypes come in the ratio one to two to one. Now group them by what they show. The one $RR$ and the two $Rr$ all bear round seeds, because each carries at least one $R$; only the single $rr$ bears wrinkled seeds. So the phenotypes come in the ratio three round to one wrinkled. The three to one that Mendel counted, and the near quarter that Darwin saw, both fall straight out of the square.

This result is worth stating on its own, for it is the first law of heredity put as a theorem. The plan of the volume names it Th27.

::: theorem thm:g1-02-segregation (The monohybrid ratios)
Let two plants, each heterozygous $Rr$ for one feature, be crossed, with the dominant allele $R$ fully masking the recessive $r$. If each parent passes $R$ or $r$ to each offspring with equal chance, and the two parents act independently, then the offspring genotypes appear in the ratio
$$ RR : Rr : rr = 1 : 2 : 1, $$
and the phenotypes in the ratio
$$ \text{dominant} : \text{recessive} = 3 : 1. $$
:::

::: proof
Each parent gives $R$ with chance $\tfrac12$ and $r$ with chance $\tfrac12$. The parents act independently, so each of the four pairings has chance $\tfrac12 \times \tfrac12 = \tfrac14$: namely $RR$, $Rr$, $rR$ and $rr$. The two middle pairings are the same genotype $Rr$, so the genotypes are $RR$, $Rr$, $rr$ with chances $\tfrac14$, $\tfrac12$, $\tfrac14$, that is $1 : 2 : 1$. The genotypes $RR$ and $Rr$ both show the dominant form and $rr$ shows the recessive form, so the dominant form has chance $\tfrac14 + \tfrac12 = \tfrac34$ and the recessive form chance $\tfrac14$, that is $3 : 1$.
:::

Mendel's own counts are the test of the theorem, and they pass it closely.

::: evidence ev:g1-02-monohybrid (Do the F2 counts match the three to one?)
*Question.* When a monohybrid cross is grown, do the offspring appear near the three to one that segregation predicts, across many features and large counts?

*Method.* Mendel crossed pure lines for each of seven features, grew the F1, let it self-fertilise, and counted every plant of the F2 by its form [@mendel1866]. Each self-cross of a heterozygous F1 is a monohybrid cross.

*Observation.* Each feature is scored as one of two sharp forms. The comparison is between the counted ratio and the predicted three to one; there is no treatment group.

*Result.* The seed-shape F2 held 5474 round and 1850 wrinkled, a ratio of 2.96 to 1. The other six features gave 3.01, 3.15, 2.95, 2.82, 3.14 and 2.84 to 1. Every one lies near 3 to 1 [@mendel1866].

*Rules out.* It rules out blending, which gives no sharp ratio, and it rules out any simple rule that would give one to one or some other value. The clustering of all seven counts near three to one is what a pair of alleles, segregating at random, must produce.

*Open.* The counts do not prove that the alleles sit on chromosomes, nor say what an allele is made of. They show only that each plant carries a pair, and hands on one at a time. Later volumes open the allele up.
:::

How close the counts come is worth a number.

::: example ex:g1-02-expected (Expected counts for a monohybrid cross)
The seed-shape F2 had $5474 + 1850 = 7324$ plants. If the ratio were exactly three to one, three quarters would be round and one quarter wrinkled:
$$ \tfrac{3}{4} \times 7324 = 5493, \qquad \tfrac{1}{4} \times 7324 = 1831. $$
Mendel counted 5474 and 1850, within 19 of each prediction. A departure this small, in a count of thousands, is the ordinary wobble of chance about a true three to one. It is the signature of a pair of alleles sorting at random.
:::

You can feel segregation work with two coins, without a single plant. Each coin stands for one parent of a monohybrid cross, and each toss stands for the allele that parent hands on.

::: lab lab:g1-02-coins (Model a monohybrid cross with two coins) {kind=home kit=kitchen hazard=1 minutes=30 days=1 replicates=3 people=none organisms="pisum-sativum" control="compare the counted ratio with the three to one that segregation predicts"}
*Question.* When two heterozygous parents are crossed, do the offspring fall near a three to one ratio of forms, and how large a count do you need before the ratio settles?

*Your prediction.* Before you start, write down the ratio of round to wrinkled you expect, and guess how far 20 tosses might stray from it.

::: safety
Coins are a choking hazard for small children, so keep them away from anyone who might swallow one. Wash your hands after handling coins, which are dirty. There is nothing else to be careful of in this activity.
:::

*You need.* Kit 0, the kitchen: two coins of different kinds, so you can tell the two parents apart, a pen and paper. Mark one face of each coin as $R$ and the other as $r$.

*Steps.*

1. Decide that heads is the allele $R$ and tails is the allele $r$. Each parent plant is heterozygous $Rr$, so a toss fairly models the allele it passes on.
2. Toss both coins together. The two faces are the two alleles of one offspring. Write its genotype: $RR$, $Rr$ or $rr$. Treat $Rr$ and $rR$ as the same.
3. Record whether the offspring is round, which is $RR$ or $Rr$, or wrinkled, which is $rr$.
4. Repeat for 20 offspring. Count the round and the wrinkled, and work out the ratio.
5. Now pool your 20 with others, or toss another 80, to reach 100 or more. Work out the ratio again.

*From tosses to a ratio.* With 20 tosses your ratio may stray far from three to one, perhaps two to one or four to one. With 100 or more it settles close to three to one, and the genotypes settle near one to two to one. This is the law of large numbers at work, and it is why Mendel needed thousands of plants, not dozens. A small count hides the true ratio in its noise.

*What could be wrong.* A bent or spun coin may not be fair; toss it, do not spin it. If you stop as soon as the ratio looks right, you bias the result; fix the number of tosses in advance. Counting $Rr$ as different from $rR$ double-counts the heterozygote and spoils the one to two to one.

*Cleaning.* Put the coins away and wash your hands.

*Next.* Add a second pair of coins for a second feature, and you have modelled the dihybrid cross of @sec:two-traits-at-once. Record the four kinds of offspring and look for the nine to three to three to one.
:::

So the law of segregation, drawn as a Punnett square, explains the whole of Mendel's monohybrid result: the vanishing in the F1, the return in the F2, the one to two to one of the genotypes, and the three to one of the forms. One question is still open. A plant that shows the dominant form may be $RR$ or $Rr$, and you cannot tell which by looking. The next section gives the cross that tells them apart.

::: check chk:g1-02-state-segregation
State the law of segregation in your own words. What happens to the two alleles of a plant when it makes its sex cells, and how many does each sex cell receive?
:::

::: check chk:g1-02-read-punnett
Draw the Punnett square for $Rr \times Rr$. Mark the genotype of each of the four cells, and use it to give both the genotype ratio and the phenotype ratio.
:::

::: check chk:g1-02-why-thousands
In the coin lab, why does the ratio settle close to three to one only with a large number of tosses? What does this tell you about why Mendel counted thousands of plants?
:::

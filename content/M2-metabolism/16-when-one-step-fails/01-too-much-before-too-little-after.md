---
title: Too much before, too little after
---

Let the tap of a kitchen sink run, and put the plug in. The water rises. You might expect it to run over the edge in the end, but many sinks have a small hole high in the wall. When the water reaches it, a second stream begins to leave, and the level comes to rest.

There is too much water before the plug, and none in the pipe after it. And some of it goes a way that it hardly ever took before. A blocked step on the map of metabolism does the same three things, as @fig:m2-16-pool-with-a-blocked-exit shows.

::: figure fig:m2-16-pool-with-a-blocked-exit {fig=m2-16-pool-with-a-blocked-exit width=1 alt="One basin three times. a, the step works: phenylalanine stands low, and a thick arrow leaves near the ground and fills a small basin, tyrosine. b, the step is blocked: a bar closes the way out, the level is high, a thin arrow called phenylpyruvate leaves near the rim, and the small basin is almost empty. c, less comes in: the bar is there, and the level is low again."}
One pool in three states. When the main way out is closed, the level rises until the side way carries off what comes in. In (c) the block is still there, but less comes in.
:::

## One amino acid and its way out

Phenylalanine is one of the twenty amino acids. You eat it with every protein, for your body cannot make it. What is not built into new protein has one main way out, in the liver. There an enzyme puts one OH group on the ring, and phenylalanine becomes tyrosine, another of the twenty.

The enzyme is called phenylalanine hydroxylase. It is a chain of 452 amino acids with an iron ion in the active site [@uniprotm2ch16]. It gives one oxygen atom from O₂ to the ring. The other goes to a helper with the long name tetrahydrobiopterin, or BH₄ for short:
$$ \text{phenylalanine} + \mathrm{O_2} + \mathrm{BH_4} \longrightarrow \text{tyrosine} + \mathrm{BH_4}\text{ with an OH group}. $$

Other enzymes fill the helper with electrons again, so a small amount serves for many turns [@vanspronsen2021]. You know this pattern from the [[coenzyme]] NAD.

From tyrosine the path goes on, as @fig:m2-16-one-path-three-blocks shows. Two steps lead to homogentisate, and a few more to fumarate and acetoacetate, old friends from Chapters 6 and 11. Tyrosine has other uses too. In the skin it becomes melanin, the dark pigment.

::: figure fig:m2-16-one-path-three-blocks {fig=m2-16-one-path-three-blocks width=1 alt="The structures of phenylalanine, tyrosine and homogentisate in a row, joined by arrows, with protein above phenylalanine. Bar 1 lies between phenylalanine and tyrosine, and an arrow in colour leads down to phenylpyruvate, out with the urine. Bar 2 lies between tyrosine and melanin. Bar 3 lies between homogentisate and fumarate with acetoacetate, which lead to carbon dioxide."}
One path and three places where it can stop. Block 1 is phenylketonuria, block 2 a form of albinism, and block 3 alkaptonuria. The side way to phenylpyruvate, in colour, carries much only when block 1 is there.
:::

::: check chk:m2-16-three-blocks
For each of the blocks 1, 2 and 3 name one molecule that you expect to rise and one that you expect to fall.
:::

## A name for the idea

In 1908 the London doctor Archibald Garrod gave four lectures about people who were born with an odd chemistry. In some, the urine turned black in the air. That is alkaptonuria, block 3, which Volume G1 has told. Garrod put three other conditions beside it: albinism, with no pigment; cystinuria, with stones of the amino acid cystine; and pentosuria, with a sugar in the urine that is not glucose [@garrod1909].

Garrod saw one plan behind the four. A path has many steps, each step has its own enzyme, and "some particular line is interfered with". Then "intermediate products are excreted incompletely burnt" [@garrod1909]. A molecule in the urine shows you where.

An **inborn error of metabolism** is an inherited condition in which one step of metabolism, a reaction or the crossing of a membrane, does not run or runs too slowly.

**Phenylketonuria** is the inborn error in which phenylalanine is hardly turned into tyrosine, in most people because both copies of the gene for phenylalanine hydroxylase are altered.

It is recessive (Volume G1): a person with one altered copy makes enough enzyme and is well. In 16,092 people from many countries 758 variants of the gene were found [@hillert2020]. Many of them leave some activity, so there is a long range from mild to severe.

::: principle prin:m2-16-blocked-step (A blocked step shows itself before and after) {scope="a step with one main enzyme, no other good way round it, and a supply that goes on" evidence=ev:m2-16-changed-diet}
The substance before the block rises until its side ways carry off what comes in. The substance after it falls, unless it comes in from elsewhere. The harm may come from the one, from the other, or from what the side ways make.
:::

Which of the three does the harm is a question for each condition on its own. In alkaptonuria it is homogentisate, before the block. In albinism it is the missing pigment, after it. And pentosuria does no harm that anyone has found. Some people were harmed all the same: their sugar was taken for the sugar of diabetes, and they were given insulin that they did not need [@pierce2011].

::: check chk:m2-16-tyrosine-from-food
A newborn cannot make tyrosine from phenylalanine. Its blood still holds some tyrosine. Where can it come from? What does that say about the amino acid tyrosine for this child?
:::

## How high does the pool rise?

Now to the first question of your prediction. A small model answers it.

::: model mod:m2-16-two-exits (A pool with two ways out) {lean="none: a model of one steady pool, not a statement of mathematics"}
The main way takes the share $a$ of the pool each hour, and the side ways together the share $b$. The pool is steady when as much goes out as comes in:
$$ \text{inflow} = (a + b) \times \text{pool}, \qquad \text{pool} = \frac{\text{inflow}}{a + b}. $$

When the main way is closed, $a = 0$ and the pool comes to rest at the inflow divided by $b$. It rises by the factor
$$ \frac{a + b}{b}. $$

*What it leaves out.* Real enzymes get full, people eat at mealtimes, and a child builds protein.
:::

So the pool does not grow for ever. The weaker the side ways, the higher it comes to rest. Let us turn the formula round and ask the blood.

::: example ex:m2-16-share-of-the-main-way (What does the height of the pool tell?)
*The two levels.* Blood plasma usually has 35 to 120 micromoles of phenylalanine in a litre [@vanspronsen2021]. We take 75 for a middle. In people with the severe form who are not treated, the median is 1,550 [@hillert2020].

*The factor.* $1550/75 \approx 21$.

*The share.* The factor is $(a + b)/b$. So the side ways carry $1/21 \approx 5$ percent of the outflow in a usual body, and the main way about 95 percent.

*Read it with care.* It is one model for all people and all ages. The result says "nearly all of it goes by one door", and not 95.0 percent.
:::

In the drawing the overflow has a name. When there is much phenylalanine, an enzyme for amino groups takes the NH₃⁺ off and leaves an oxygen in its place, as in every [[transamination]]. The product is phenylpyruvate, a relative of pyruvate with a ring on its end. It leaves with the urine. In 1934 it was the first thread that anyone pulled.

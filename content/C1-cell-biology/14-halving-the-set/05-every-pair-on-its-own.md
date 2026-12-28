---
title: Every pair on its own
---

Crossing over mixes the DNA within a pair. A second mixing works between the pairs. Go back to step 2 of @mech:meiosis, where the 23 pairs line up across the middle of the cell. Each pair has a mother's homologue and a father's homologue. When a pair lines up, either member can face either end of the cell, and each pair settles this on its own, with no regard for the others. This is **independent assortment**. @fig:independent-assortment shows it for two pairs.

::: figure fig:independent-assortment {fig=c1-14-independent-assortment width=0.8 alt="Two pairs of chromosomes at the middle of a cell, a long pair and a short pair, mother's copies in one shade and father's in another. Two layouts are drawn. In the first, both mother's chromosomes face the top. In the second, mother's long and father's short face the top. Arrows show that each layout sends a different mix to each end."}
Two pairs can line up in two ways. Each way sends a different mix of mother's and father's chromosomes to each end. With 23 pairs the number of ways is far larger. Not to scale.
:::

With two pairs there are only a few ways to line up, but the human cell has 23 pairs. Each pair is a yes or no, a coin thrown on its own: mother's member to the top, or father's. The number of different mixes is two multiplied by itself 23 times.

::: example ex:count-combinations (How many kinds of gamete from the line-up on its own)
A human cell has 23 pairs of chromosomes [@tjio1956]. Each pair lines up in one of two ways, on its own. So the number of different mixes of whole chromosomes a cell can send to a gamete is
$$ 2^{23} = \qty{8388608}{}. $$
That is more than eight million kinds of gamete from the line-up on its own, before any crossing over. Two parents together give
$$ 2^{23} \times 2^{23} = 2^{46} \approx \qty{7.0e13}{} $$
different mixes of whole chromosomes in a child, about 70 trillion. And this still leaves out crossing over, which cuts and joins within each chromosome and makes the true number far larger again.
:::

So two mixings work at once. Crossing over, from @sec:crossing-over, makes each single chromosome a new patchwork of its two parents. Independent assortment then deals these patchwork chromosomes into gametes in millions of ways. Together they are why a sperm or an egg is almost never the same as any made before it, and why two children of the same parents, who are not identical twins, are never the same. @fig:combinations lays the two mixings side by side.

::: figure fig:combinations {fig=c1-14-combinations width=0.7 alt="Two boxes. The left box, independent assortment, shows three pairs giving eight columns of outcomes like a small tree. The right box, crossing over, shows one chromosome cut and rejoined at two points into many patterns. A times sign stands between them, and a line beneath says that the two together give far more than either one."}
The two sources of new mixtures. Independent assortment chooses whole chromosomes; crossing over cuts within them. Their effects multiply.
:::

::: principle prin:every-gamete-differs (Every gamete is a new mixture) {scope="meiosis in humans and other animals with pairs of chromosomes" evidence=ev:crossover-counts}
Two steps of meiosis mix the parents' chromosomes. Independent assortment sends either member of each pair to a gamete, on its own, giving $2^n$ mixes for $n$ pairs. Crossing over swaps pieces within each pair. Together they make almost every gamete a new combination, so children of the same parents differ.
:::

::: check chk:count-two-pairs
A made-up animal has only 2 pairs of chromosomes. From independent assortment on its own, how many kinds of gamete can it make? Draw the line-ups to check your count.
:::

::: check chk:why-siblings-differ
Your brother or sister, if you have one, is not your copy. Name the two steps of meiosis that make this so, and say in one line what each one mixes.
:::

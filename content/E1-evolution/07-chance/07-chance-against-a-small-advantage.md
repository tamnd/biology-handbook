---
title: Chance against a small advantage
---

A museum keeps the bones of a male elephant seal that was killed in 1884. A century later a team read his DNA and looked at places where a variant breaks a gene, so that its protein is short or missing. At almost none of these places did he have two broken copies: at about 1 of 1,000. At 287 of 1,000 he had one. In 180 living seals the picture is another one. At 379 of 1,000 of these places both copies are broken [@hoelzel2024].

A broken gene is seldom good for its carrier. If the variants were harmful, why did they become so common? Until now all beads were equal. It is time to make one a little better or a little worse.

## A loaded draw

Go back to the cup, and let red have a small advantage. Each red bead now counts a little more in the draw than a white one: 1.01 times as much. We write the extra as $s = 0.01$ and call it the advantage of red for one generation. In the words of Chapter 5, the relative [[fitness]] of red is $1 + s$.

In a huge population you know what happens. Red gains about 1 percent on white in each generation, and after some hundreds of generations it has won. In a cup of 20 beads this gain is at most one twentieth of a bead. The accidents of the draw move the count by one or two beads in each generation, up as often as down. The advantage is there, but you cannot hear it for the noise.

::: model mod:e1-07-advantage (A small advantage in a small population) {lean="none: an approximation that is quoted from its source, not derived here"}
*Assumptions.* A population has $N$ copies of a gene in each generation. A variant has the share $p$ at the start. Each copy of the next generation is drawn at random with putting back, but a copy of the variant is $1 + s$ times as likely to be taken as another copy. The advantage $s$ is small, and it stays the same. There is no new mutation and no movement from outside.

*Result.* The chance that the variant is fixed in the end is about
$$ \frac{1 - e^{-2Nsp}}{1 - e^{-2Ns}}, $$ {#eq:e1-07-advantage}
where $e$ is the base of natural logarithms, about 2.718. Motoo Kimura found the general formula in 1962 [@kimura1962].

*Where it fails.* It is an approximation for small $s$. It does not hold when the advantage changes with the weather or with the share, or when the size of the population changes.
:::

You need not derive the formula. Look at what stands in it. The advantage $s$ and the size $N$ appear only as the product $Ns$. So there is one number that decides how loud selection is against chance.

- If $Ns$ is much smaller than 1, the chance of fixation is close to $p$, as for a neutral variant. Chance decides.
- If $Ns$ is much larger than 1, a better variant that has a fair share at the start is almost sure to win, and a worse one is almost sure to be lost. Selection decides.
- Around 1 both have a say.

For a harmful variant $s$ is below zero, and you look at the size of $Ns$ without the sign.

@fig:e1-07-advantage shows this for a start share of 0.2. The curve for 20 copies is a gentle slope. Even a variant that costs 1 percent in each generation is fixed in 17 of 100 such populations, and a neutral one in 20. The curve for 1,000 copies is a cliff. A cost of 1 percent means certain loss, and a gain of 1 percent wins in 98 of 100.

::: figure fig:e1-07-advantage {fig=e1-07-advantage width=0.9 alt="A graph of the chance of fixation from 0 to 1 against the advantage of the variant in one generation, from minus 5 to plus 5 percent. All curves pass through 0.2 at zero advantage. The curve for 20 copies rises slowly from 0.08 at minus 5 to 0.38 at plus 5. The curve for 100 copies rises faster, from near 0 to 0.86. The curve for 1,000 copies is near 0 on the left side, jumps up close to zero and is near 1 on the right side."}
The chance that a variant with a start share of 0.2 is fixed, calculated with @eq:e1-07-advantage. In a small population the curve is flat: a small advantage or cost changes little. In a large population it is steep, and a small advantage decides.
:::

::: example ex:e1-07-one-good-copy (One good new copy)
A mutation makes one copy of a variant with an advantage of 1 percent, $s = 0.01$. The start share is $p = 1/N$.

*Twenty copies.* $2Ns = 0.4$ and $2Nsp = 0.02$. The chance is $(1 - e^{-0.02})/(1 - e^{-0.4}) = 0.0198/0.330 = 0.060$. A neutral copy has 0.050. The advantage hardly shows.

*A thousand copies.* $2Ns = 20$ and $2Nsp = 0.02$. The chance is $0.0198/1.00 = 0.020$. A neutral copy has 0.001. The advantage makes fixation 20 times as likely.

*The surprise.* Even in the large population the good variant is lost in 98 of 100 cases. While it is rare, a few accidents are enough to end it.
:::

So chance rules at two places: in small populations, and in every population while a variant is rare. The best variant in the world can be lost in the first generation, if the one mouse that carries it is caught by an owl. For a new variant with a small advantage in a large population the chance to win is about $2s$ [@kimura1962]. In Volume E2 you will derive this.

## Back to the broken genes

Now the seals make sense. Think of a variant that costs its carriers 1 percent of their young. In a population of 10,000 copies $Ns$ has the size 100, and selection keeps the variant rare. Then the population falls to a few dozen copies. $Ns$ is now less than 1. For this variant the difference between good and bad has gone, and chance moves it like a neutral one. Many harmful variants are lost, because they are rare. Some become common.

::: evidence ev:e1-07-broken-genes (Did harmful variants become common in the seals?)
*Question.* Did variants that break genes become more common in the northern elephant seal through the bottleneck?

*Method.* Find places in the genome where some seals carry a variant that cuts a protein short or stops it. At each place note whether a seal has none, one or two broken copies. Compare a male of 1884 with 180 adults of today [@hoelzel2024].

*Control.* The male from 1884 stands for the time before. A better comparison would have many old animals, but most old DNA was too damaged for this.

*Result.* The male had two broken copies at 0.1 percent of the places and one at 28.7 percent. The seals of today have two at 37.9 percent and one at 19.3 percent. If you count copies, the share of broken ones went from about 14 to about 48 in 100.

*Rules out.* It rules out the idea that a bottleneck leaves only strong and healthy variants. The survivors were not a choice of the best.

*Open.* One old animal is a small sample. The places were found in living seals for the most part, and this makes variants that are common today easier to find. How much harm these variants do is mostly not known. Another team concludes from its models that the bottleneck also removed many harmful variants from the species [@hoffman2024]. Both can be true, because most rare variants are lost and a few become common.
:::

## What this means for a rare species

A species that has become rare is under two dangers from chance. It loses variants that could help it in a new situation. It also becomes unable to get rid of variants that do a little harm. Both get worse with each generation in the neck. For people who protect rare animals this gives a plain rule: let the numbers grow fast, and do not let a population stay small for long. Where it is possible, they also bring in a few animals from another population, because one visitor can bring back what chance has taken.

::: check chk:e1-07-who-decides
For each case work out $Ns$ and say whether chance or selection decides.

1. A gain of 0.1 percent in a population of 50 copies.
2. A gain of 0.1 percent in a population of 100,000 copies.
3. A cost of 2 percent in a population of 500 copies.
:::

::: check chk:e1-07-lost-though-better
A new variant raises the number of young by 5 percent, and still it is gone after three generations in a large population. Does this show that the variant was not better after all? Explain.
:::

::: check chk:e1-07-read-curve
Use @fig:e1-07-advantage. A harmful variant costs 5 percent in each generation. In which of the three populations can it still be fixed? About how often?
:::

---
title: Two rules of chance
---

Take one self-fertilised hybrid pea plant. Chapter 2 showed what is happening inside it. The plant carries two factors for seed shape, one round and one wrinkled. When it makes a sex cell, that cell gets one of the two factors, chosen at random, as a tossed coin gets one of two faces. A seed forms when a pollen cell meets an egg cell, so each seed draws one factor from the pollen side and one from the egg side. Two draws, each a fair one-in-two, decide the seed. The counts in a whole pod come from adding up many such pairs of draws. To predict them you need to combine the chances of single draws, and there are two ways to do it.

The idea of a probability itself comes from Math 3.0, Volume S21, and this chapter takes it as known. A probability is a number from 0 to 1 that says how often an outcome happens in the long run: 0 never, 1 always, and 1/2 for a fair coin. Everything here is built from that one idea with two rules.

The first rule is for an outcome that needs several things to happen together. A seed is wrinkled only if it draws the wrinkled factor from the pollen *and* the wrinkled factor from the egg. Each draw has chance 1/2, and the two draws are independent: which factor the pollen carries tells you nothing about which the egg carries. For independent events you multiply.

::: definition def:product-rule (The product rule)
The **product rule** says that the chance of two or more independent events all happening is the product of their separate chances. If event $A$ has chance $P(A)$ and event $B$ has chance $P(B)$, and the two do not affect each other, then
$$ P(A \text{ and } B) = P(A) \times P(B). $$
Two events are independent when knowing that one happened does not change the chance of the other.
:::

So a wrinkled seed from a selfed hybrid has chance $1/2 \times 1/2 = 1/4$. The same multiplication gives the other seeds. A seed is round-breeding (two round factors) with chance $1/2 \times 1/2 = 1/4$. It is a hybrid again (one of each) in two ways, round-from-pollen with wrinkled-from-egg or the reverse, and you will see in a moment how to add those.

The product rule reaches across genes as well as within one. Seed shape and seed colour are carried by factors that sort independently, which is where the 9 : 3 : 3 : 1 ratio of a two-gene cross comes from (Th27, proved in Chapter 2). A seed that is both wrinkled and green needs a wrinkled result, chance $1/4$, *and* a green result, chance $1/4$. These are independent, so the chance of both is $1/4 \times 1/4 = 1/16$, the smallest part of the 9 : 3 : 3 : 1 pattern.

::: example ex:g1-03-all-dominant (All three dominant from a triple hybrid)
A plant is a hybrid for three independent genes at once, and is self-fertilised. What is the chance that one of its offspring shows the dominant form of all three traits?

For a single selfed hybrid, the dominant form appears with chance $3/4$ (you will add the two parts of this below). The three genes sort independently, so by the product rule the chance of the dominant form at all three is
$$ \frac{3}{4} \times \frac{3}{4} \times \frac{3}{4} = \frac{27}{64} = 0.42. $$
So about 27 of every 64 offspring, a little under half, show all three dominant forms. The number 27 is the largest part of the 27 : 9 : 9 : 9 : 3 : 3 : 3 : 1 pattern of a three-gene cross.
:::

The second rule is for an outcome that can happen in more than one separate way. A seed shows the round form if it is round-breeding *or* a hybrid, because both look round. These two cannot both be true of one seed, so they are mutually exclusive, and for mutually exclusive events you add.

::: definition def:sum-rule (The sum rule)
The **sum rule** says that the chance of either of two mutually exclusive events is the sum of their separate chances. If events $A$ and $B$ cannot both happen at once, then
$$ P(A \text{ or } B) = P(A) + P(B). $$
Two events are mutually exclusive when the happening of one leaves no room for the other.
:::

The round form of a selfed hybrid therefore has chance $1/4 + 1/2 = 3/4$: the $1/4$ for a round-breeding seed plus the $1/2$ for a hybrid, which also looks round. The wrinkled form has chance $1/4$. Round to wrinkled is $3/4$ to $1/4$, which is three to one. The two rules together have rebuilt the ratio of the opening count from the single draws that make it.

::: example ex:g1-03-two-ways (A seed that breeds true)
From a selfed two-gene hybrid, what is the chance that a seed breeds true for both traits, that is, carries two identical factors at each gene?

At one gene a seed carries two identical factors in two exclusive ways: two round factors, chance $1/4$, or two wrinkled factors, chance $1/4$. By the sum rule the chance of breeding true at that gene is $1/4 + 1/4 = 1/2$. The two genes are independent, so by the product rule the chance of breeding true at both is
$$ \frac{1}{2} \times \frac{1}{2} = \frac{1}{4}. $$
This worked example uses both rules in turn: add across the ways one gene can breed true, then multiply across the two independent genes. Most problems in this chapter are built the same way.
:::

The order is always the same. Break the outcome into single draws. Multiply along a path where several things must all happen. Add across the separate paths that reach the same result. @fig:g1-03-product-sum draws this for the selfed hybrid, with two branchings for the two draws. You find the chance of a path by multiplying along it, and the chance of a seed kind by adding the paths that end in it.

::: figure fig:g1-03-product-sum {fig=g1-03-product-sum width=0.95 alt="A probability tree for a self-fertilised hybrid. On the left a single point splits into two branches for the pollen draw, each labelled one half: round factor R and wrinkled factor r. Each of those splits again into two branches for the egg draw, each labelled one half, giving four end points: R with R, R with r, r with R, r with r. Beside each end point is the product of the two halves, one quarter. A bracket on the right groups the four ends into seed kinds: the single RR end is round-breeding, chance one quarter; the two mixed ends Rr and rR are added to give the hybrid, chance one half; the single rr end is wrinkled, chance one quarter. A note reads multiply along a branch, add across the branches that give the same seed."}
Multiply along a branch; add across the branches that end in the same seed. The two mixed paths both give a round-looking hybrid seed, so their chances add to $1/2$. Round-breeding and hybrid both look round, so the round form has chance $1/4 + 1/2 = 3/4$.
:::

::: check chk:g1-03-multiply-or-add
A seed from a selfed hybrid is wrinkled only if it draws the wrinkled factor from both parents. Do you multiply or add the two one-half chances, and why? What is the result?
:::

::: check chk:g1-03-round-three-quarters
Show, using both rules, why the round form of a selfed hybrid has chance $3/4$. Name which step uses the product rule and which uses the sum rule.
:::

::: check chk:g1-03-independent
The product rule needs the two draws to be independent. In your own words, what does independent mean here, and why is the draw from the pollen independent of the draw from the egg?
:::

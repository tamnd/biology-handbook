---
title: Heterozygote advantage
---

In the 1950s Terumi Mukai and Allan Burdick kept fruit flies, *Drosophila melanogaster*, with an allele much like the one in Dawson's beetles. A fly with two copies of it dies before it is an adult. By the rule of the last section its share should creep down towards 0. It did not. It fell for some generations and then stayed at about one copy in five [@mukai1959]. An allele that kills stayed common. How can that be?

::: evidence ev:e1-06-flies (Why does a lethal allele stay common?)
*Question.* Does the lethal allele go to 0 as a plain recessive does, or does something hold it?

*Method.* Mukai and Burdick started two populations with the normal allele at the share 0.5 and bred each of them for 15 generations. The normal allele rose, but only to about 0.79. A plain recessive lethal would have left it near 0.94 by then. So they started two more populations from the other side, with the normal allele at 0.975 [@mukai1959; @herron2014tutorial].

*Control.* The second start is the control for time. If the first populations were only slow on their way to 1, a population that starts above 0.79 should go on up.

*Result.* The normal allele went *down* from 0.975 to about 0.79. Both starts met at the same share.

*Rules out.* It rules out a harmful allele that is only slow to leave, because then no population would lose the normal allele. A share that is reached from both sides is held there by something.

*Open.* The best reading is that flies with one copy do better than normal flies. But a good allele of a *neighbouring* gene, passed on together with the lethal one, could give the same result. The authors tested this in four more populations with other backgrounds, where the heterozygotes also became common and later declined somewhat [@mukai1961].
:::

::: definition def:e1-06-heterozygote-advantage (Heterozygote advantage) {lean="none: a name for an order of three fitness values, not a statement"}
There is **heterozygote advantage** at a gene when the individuals with two unlike alleles have a higher fitness than those with either pair of like alleles. In letters: $w_{12}$ is larger than $w_{11}$ and larger than $w_{22}$.
:::

## Where the two pushes cancel

Look at the bracket of @prop:e1-06-allele-change once more: $p(w_{11} - w_{12}) + q(w_{12} - w_{22})$. With heterozygote advantage the first difference is negative and the second is positive. When $A$ is common, the first part wins and $A$ falls. When $A$ is rare, the second part wins and $A$ rises. Between the two there is one share at which the parts cancel and nothing moves.

::: principle prin:e1-06-balance (Selection can hold two alleles) {scope="one gene with two alleles, random mating, constant fitness values, a large population" evidence=ev:e1-06-flies}
With heterozygote advantage, selection moves the share of $A$ from any start between 0 and 1 towards the balance
$$ p_\mathrm{e} = \frac{w_{12} - w_{22}}{(w_{12} - w_{11}) + (w_{12} - w_{22})}, $$
and holds it there. The small e stands for "equilibrium", a state that does not change.
:::

Read the formula in words. Each of the two like pairs pays a price: the amount by which its fitness lies below the heterozygote. The share of $A$ at the balance is the price of $aa$ divided by the two prices together. The more it costs to be $aa$, the more $A$ there is.

You can use the formula backwards. In the flies $w_{12} = 1$ and $w_{22} = 0$, so the price of the lethal pair is 1. A balance at 0.79 then needs a price of 0.27 for the normal pair, because $1/(1 + 0.27) = 0.79$. So the normal flies had a fitness of about 0.73 of the heterozygotes. This number is our calculation from the balance and not a count of flies. The curves of @fig:e1-06-balance use it.

::: figure fig:e1-06-balance {fig=e1-06-balance width=0.95 alt="A graph of the share of the normal allele against generation 0 to 30. One curve starts at 0.5 and rises. Another starts at 0.975 and falls. Both bend into a dashed level line at 0.79. A third, thin dashed curve starts at 0.5 and goes on up towards 1; it is the rule for a plain recessive lethal."}
Two starts, one balance. The solid curves are calculated with the fitness values 0.73, 1 and 0, which put the balance at 0.79, the share that the populations of Mukai and Burdick came to. The thin dashed curve shows what a plain recessive lethal allele would do.
:::

## The sickle allele where malaria is common

People carry the best-studied case. Haemoglobin is the protein that carries oxygen in red blood cells. One allele of its gene, called S, changes one amino acid; the common allele is called A. A child with two copies of S has sickle cell disease, a serious illness. A child with one copy is in most conditions healthy. In 1954 Anthony Allison reported that children with one copy suffered less from malaria [@allison1954]. A later study in western Kenya followed young children and found fewer deaths among those with one S copy, above all between 2 and 16 months of age [@aidoo2002].

So where malaria is common there are two prices. Children with two A copies die more often of malaria, and children with two S copies suffer from sickle cell disease.

::: example ex:e1-06-sickle-balance (The balance of the sickle allele)
For places with much malaria, Philip Hedrick estimated the relative fitness as $w_{11} = 0.86$ for AA, $w_{12} = 0.98$ for AS and $w_{22} = 0.11$ for SS [@hedrick2012]. (His standard with the value 1 is a third allele, C.) The share of S at the balance is the price of AA over both prices:
$$ q_\mathrm{e} = \frac{w_{12} - w_{11}}{(w_{12} - w_{11}) + (w_{12} - w_{22})} = 0.12. $$
So about one copy in eight is S, which is the value that Hedrick gives. At this share about 21 of each hundred newborn children have one S copy, and between 1 and 2 have two.
:::

Look at both sides of that result. Many children are protected, and in each generation some are born with a serious disease. Selection does not find the best state for the population. It stops where the two prices cancel.

The balance also depends on the place. Without malaria the price of AA is gone, and S is then a plain harmful recessive that falls slowly, as in @sec:many-generations. "Good allele" and "bad allele" are not properties of the DNA. They are results of the DNA in a place.

This section explains why an allele can stay common. It is not medical advice. A person who has a question about sickle cell disease or malaria should ask a doctor or a nurse.

::: check chk:e1-06-equal-prices
Two alleles have heterozygote advantage, with $w_{11} = 0.9$, $w_{12} = 1$ and $w_{22} = 0.9$. Where is the balance? Where is it when $w_{22}$ falls to 0.7?
:::

::: check chk:e1-06-no-malaria
A country ends malaria. What happens to the share of S over the next generations, and why does it not drop to 0 soon?
:::

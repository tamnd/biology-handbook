---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For every claim, ask the two questions of this chapter: is the trait a single gene, and if it were, could acting on the affected people move the allele? Give allele frequencies as decimals and generation counts as whole numbers.

::: exercise exr:g1-16-two-arms {level=1 kind=context}
Eugenics came in two arms.

1. Define positive eugenics and negative eugenics in one sentence each.
2. Give one method each arm used.
3. Which arm reached the law and did the great harm, and what assumption did both arms share?
:::

::: exercise exr:g1-16-fails-twice {level=1 kind=context}
The chapter says the central eugenic claim fails twice over, even before any history is read.

1. State the first failure, about the traits themselves.
2. State the second failure, about what a sterilisation programme could achieve.
3. Why is the second failure worth showing, when the first is already enough to reject the programme?
:::

::: exercise exr:g1-16-determinism {level=1 kind=context}
Define genetic determinism in your own words. Then say, for each of the three results below, which part of determinism it argues against.

1. Johannsen's beans (Chapter 1).
2. Nilsson-Ehle's wheat (Chapter 15).
3. Penetrance and expressivity (Chapter 5).
:::

::: exercise exr:g1-16-carrier-count {level=1 kind=computation}
A recessive condition is caused by an allele with frequency $q = 0.02$, so $p = 0.98$.

1. What fraction of the population shows the condition?
2. What fraction are healthy carriers?
3. How many carriers are there for each affected person?
:::

::: exercise exr:g1-16-rarer-worse {level=2 kind=data}
Three recessive alleles have frequencies $q = 0.1$, $q = 0.01$ and $q = 0.001$. Take $p = 1 - q$ in each case.

| $q$ | affected $q^2$ | carriers $2pq$ | carriers per affected |
| --- | --- | --- | --- |
| 0.1 | ? | ? | ? |
| 0.01 | ? | ? | ? |
| 0.001 | ? | ? | ? |

1. Fill in the three columns.
2. What happens to the number of carriers per affected person as the allele gets rarer?
3. For each allele, what share of all copies is held by healthy carriers? What is the pattern?
:::

::: exercise exr:g1-16-generations {level=2 kind=computation}
A programme prevents every person who shows a recessive condition from having children, in every generation, with no exception. The allele starts at $q_0 = 0.02$. Use the result that the number of generations to reach a frequency $q_t$ is $1/q_t - 1/q_0$.

1. How many generations to halve the frequency, to $q_t = 0.01$?
2. How many generations to bring it to $q_t = 0.002$?
3. At thirty years to a generation, how many years is your answer to part 2?
:::

::: exercise exr:g1-16-buck {level=2 kind=context}
In 1927 the Supreme Court ruled in *Buck v. Bell* that Virginia could sterilise Carrie Buck.

1. State what the court decided and the reason it gave.
2. Using the genetics of @sec:most-copies-are-hidden, explain why sterilising Carrie Buck could not have removed a recessive allele from the population.
3. Later study found the case was built on almost nothing. Does that finding change the genetic argument in part 2? Say why or why not.
:::

::: exercise exr:g1-16-two-abuses {level=2 kind=context}
Eugenics and Lysenkoism are both called abuses of science.

1. What did eugenics do to genetics, and what did Lysenkoism do to genetics?
2. Give one cost of each.
3. State the one thing the two abuses have in common.
:::

::: exercise exr:g1-16-timeline {level=2 kind=data}
Put these events in order, and give the year of each: the German sterilisation law; Galton coins the word eugenics; the first compulsory sterilisation law in the world; *Buck v. Bell*; the Lysenko session that banned genetics in the Soviet Union; the rediscovery of Mendel's work.

1. List the six events in order, each with its year.
2. Sort the first five events. Which one is a result of science, which one names a programme, and which are negative eugenics put into law?
3. The Lysenko session stands apart from the others. Why?
:::

::: exercise exr:g1-16-is-ought {level=2 kind=context}
"Our study shows this allele is rare, so the state should prevent its carriers from having children."

1. Name the two separate claims packed into this one sentence.
2. Which claim can a measurement settle, and which cannot?
3. Name the move this chapter warns against, and say in one sentence why the sentence is unsound even if the measurement is correct.
:::

::: exercise exr:g1-16-derive-hidden {level=3 kind=derivation}
Work in terms of $p$ and $q$ with $p + q = 1$, using the Hardy-Weinberg fractions $p^2$, $2pq$ and $q^2$.

1. Show that the number of carriers for each affected person is $2p/q$.
2. Each affected person holds two copies of the recessive allele and each carrier holds one. Show that the share of all copies held by carriers is exactly $p$.
3. Use the two results to explain, in words, why a rare recessive allele is almost entirely hidden from a programme that acts on the trait.
:::

::: exercise exr:g1-16-derive-generations {level=3 kind=derivation}
Start from the recurrence @eq:g1-16-recurrence, $q' = q/(1+q)$, for the frequency of a recessive allele when every affected person is prevented from having children.

1. Take the reciprocal of both sides and show that $1/q' = 1/q + 1$.
2. Conclude that after $t$ generations the frequency $q_t$ satisfies $1/q_t = 1/q_0 + t$, and so $t = 1/q_t - 1/q_0$.
3. Use this to explain why the fall is so slow for a rare allele, and why halving a frequency of $q_0 = 0.001$ takes a thousand generations.
:::

::: exercise exr:g1-16-mainstream {level=3 kind=context}
A common view is that eugenics was fringe pseudoscience done by a few cranks.

1. Give three facts from this chapter that show eugenics was mainstream science, not a fringe.
2. The chapter calls this the real warning. Explain what the warning is.
3. The science of the gene in Chapters 1 to 15 is sound, yet it was put to this use. Write two or three sentences on how a reader should hold both facts at once, drawing on @sec:genetics-misused-across-scales.
:::

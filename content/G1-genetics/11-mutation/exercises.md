---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For every rate, keep the per gene per generation in mind, and for every line ask first: is it straight, and does it pass through the origin?

::: exercise exr:g1-11-terms {level=1 kind=context}
Match each term to its meaning: point mutation, mutagen, spontaneous mutation, induced mutation, forward mutation, reverse mutation, mutation rate, genetic screen.

1. A change in a single letter of DNA.
2. An agent that raises the mutation rate.
3. A mutation that happens on its own, with no outside cause.
4. A mutation an outside agent causes.
5. A mutation that breaks a working gene.
6. A mutation that mends a broken gene back to working.
7. The chance, per gene per generation, that a new mutation appears.
8. A search through many organisms for the rare ones whose phenotype has changed.
:::

::: exercise exr:g1-11-forward-vs-reverse {level=1 kind=context}
For almost every gene, the forward mutation rate is higher than the reverse rate.

1. Explain why, in terms of the number of ways to break a gene and the number of ways to mend it.
2. A screen collects mostly forward mutants. Why does the higher forward rate help the screen?
3. Is a reverse mutation impossible, or only rarer? Say what it would have to do.
:::

::: exercise exr:g1-11-not-bad {level=1 kind=context}
A friend says every mutation is harmful.

1. Give the reason most new point mutations are neither harmful nor helpful.
2. Name one way a mutation can be useful to a population over time.
3. Which section's study shows that a child carries many new mutations, most of them unnoticed?
:::

::: exercise exr:g1-11-read-the-line {level=2 kind=computation}
Muller's dose-response line is straight and passes through the origin: with no dose, only the spontaneous background; each unit of dose adds the same amount to the rate. Suppose one unit of dose doubles the rate above the background.

1. By what factor is the rate above background raised by two units of dose?
2. By four units?
3. The line has no threshold. Explain what that means for a person choosing between a small dose and none.
:::

::: exercise exr:g1-11-expected-count {level=2 kind=computation}
A gene mutates at a rate of $1 \times 10^{-5}$ per gene per generation.

1. In a sample of 500,000 copies of the gene, how many new mutants do you expect in one generation?
2. In a sample of 2,000,000 copies?
3. A second gene, ten times longer, mutates ten times as often. What is its rate, and how many mutants would you expect among 500,000 copies?
:::

::: exercise exr:g1-11-fathers-age {level=2 kind=computation}
The count of new point mutations in a child rises by about two for each extra year of the father's age.

1. A man has one child at 22 and another at 37. About how many more new mutations do you expect in the second child, from his age only?
2. If a child of a 20-year-old father carries about 40 new mutations, about how many would you expect for a child of a 36-year-old father?
3. The mother's age adds much less to the count, about a quarter as much for each year [@jonsson2017]. Say why, using how eggs and sperm are made. Then say why copying errors cannot be the cause of the small rise that is left.
:::

::: exercise exr:g1-11-dose-table {level=2 kind=data}
A fly stock is given rising X-ray doses and the rate of a certain mutation is measured. The background rate, at zero dose, is 2 in 100,000.

| Dose (units) | Mutations per 100,000 |
| --- | --- |
| 0 | 2 |
| 1 | 5 |
| 2 | 8 |
| 3 | 11 |

1. Subtract the background from each row to get the induced part. Is the induced part proportional to the dose?
2. Estimate the induced rate added per unit of dose.
3. Does the line show a threshold, a dose below which no mutations are induced? Say how the table tells you.
:::

::: exercise exr:g1-11-design-fluctuation {level=2 kind=context}
You suspect a bacterium gains resistance to a drug only after meeting it, not before.

1. Describe, in outline, the fluctuation test that would decide this.
2. State what the spread of resistant counts across many parallel cultures should look like under each of the two ideas.
3. Which spread did Luria and Delbrück find, and what does it show?
:::

::: exercise exr:g1-11-design-screen {level=3 kind=context}
You want to find the genes a fruit fly needs to form a normal wing.

1. Describe a genetic screen that would collect flies with faulty wings, saying where the mutagen comes in and what you look for.
2. Why does the screen need a mutagen, rather than searching untreated flies?
3. A second laboratory wants genes needed for normal eye colour instead. What changes in the method, and what stays the same?
:::

::: exercise exr:g1-11-indirect-rate {level=3 kind=derivation}
A dominant condition is harmful enough that affected people have no children, so every case is a new mutation. In a large town, 12 babies with the condition are born among 300,000 births in a year.

1. Estimate the mutation rate for this gene, per gene per generation. Remember each baby has two copies of the gene that could have mutated.
2. Explain why a condition that stops reproduction can still appear in every generation at a steady rate.
3. Why does this indirect count give a forward rate, and not a reverse rate?
:::

::: exercise exr:g1-11-why-father {level=3 kind=derivation}
Sperm come from a cell line that keeps dividing through a man's life; a woman's eggs are made once, early, and then wait.

1. Explain why more cell divisions mean more new mutations passed on.
2. Suppose copying errors were the only cause of new mutations. Predict how the number of new mutations from the father should change with his age, and how the number from the mother should change with hers.
3. Kong and colleagues found about two more mutations per year of the father's age. A larger study found about 1.51 more per year of the father's age and 0.37 more per year of the mother's [@jonsson2017]. Say which part of these results the cell-division picture explains, which part it does not, and what it would take to overturn it.
:::

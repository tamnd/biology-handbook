---
title: Measuring the rate
---

Now that a mutation can be counted, you can ask how often it happens. The answer is a number, the mutation rate, and it is one of the most useful numbers in genetics. It is small, so small that it is easy to get the sense of it wrong, and the rest of this chapter turns on reading it and working with it.

::: definition def:g1-11-mutation-rate (Mutation rate)
The **mutation rate** of a gene is the chance that the gene changes to a new [[allele]] in one passage from parent to offspring. It is counted per gene per generation, and written $u$. It is a probability, a pure number between 0 and 1. For most genes $u$ is between about one in a million and one in ten thousand per generation. The forward rate and the reverse rate are two different numbers for the same gene; the forward rate is almost always the larger.
:::

A rate of one in a hundred thousand sounds like almost never, and for one gene in one person it nearly is. But a population has many people, and a genome has many genes, and small chances add up over large numbers. The way to feel a rate is to turn it into an expected count, exactly as you learned to turn a ratio into an expected number in Chapter 3. Multiply the rate by the number of chances.

::: estimate est:g1-11-expected-mutants (How many new mutants in a city?)
A gene has a mutation rate of about $u = 0.00001$, that is one in a hundred thousand per generation. A city records one million births in a generation. Each child grew from two gametes, one from each parent, so two copies of the gene were passed for each birth. The expected number of children born with a fresh mutation at that one gene is the rate times the number of copies passed:
$$ 2 \times 1{,}000{,}000 \times 0.00001 = 20. $$
So about twenty children in the city carry a brand-new allele of that single gene. Across the twenty thousand or so genes of the genome, almost every child carries some new change. A rate that is nothing for one gene is a great deal for a genome or a population.
:::

How is the rate measured? There are three ways, and they agree. The first is a direct count of a new dominant trait. Find children born with a dominant condition to two parents who do not have it. Each such child must carry a fresh mutation, because neither parent could pass on an allele they did not have. Count the fresh cases, divide by twice the number of births, and you have the rate. For achondroplasia, a form of dwarfism that is dominant and easy to see at birth, this direct count gives a rate of about $1 \times 10^{-5}$ per generation [@griffiths2020].

The second way is indirect, and it is older and cleverer. A harmful recessive allele is removed from a population slowly, as the few who carry two copies have fewer children. If the allele persists at a steady level all the same, then new mutation must be replacing exactly what selection removes. J. B. S. Haldane used this balance in 1935 to estimate the mutation rate of the haemophilia gene, which lies on the X chromosome and kills by bleeding. He reasoned from how many copies are lost to the disease each generation, and found a rate of about two in a hundred thousand [@haldane1935]. He never saw a single mutation; he inferred the rate from the bookkeeping of a whole population.

The third way is the most direct of all, and it is new. Read the whole DNA sequence of a mother, a father and their child, letter by letter, and look for letters in the child that match neither parent. Each such letter is a mutation that arose fresh in the gametes that made the child. This is how the rate is measured today, and @sec:the-fathers-age follows one such study in detail. @fig:g1-11-rate-bar sets a few measured per-gene rates side by side.

::: figure fig:g1-11-rate-bar {fig=g1-11-rate-bar width=0.9 alt="A bar chart of mutation rate per gene per generation for five human genes, drawn on a logarithmic scale from one in ten million at the bottom to one in ten thousand at the top. The bars, from tallest to shortest: neurofibromatosis about one in ten thousand; Duchenne muscular dystrophy about one in ten thousand; haemophilia A about three in a hundred thousand; achondroplasia about one in a hundred thousand; Huntington disease about one in a million, the shortest bar. Each bar is labelled with its gene, and its height is read against dashed lines at each tenfold step. A note reads the rates differ about a hundredfold, mostly because the genes differ in size."}
Measured mutation rates for five human genes, per gene per generation, on a logarithmic scale [@griffiths2020]. The rates range about a hundredfold. A large gene is a larger target and tends to a higher rate; Duchenne muscular dystrophy, from one of the largest human genes, sits near the top. These are classic per-locus estimates, and each depends on the gene and on how it was counted.
:::

Two things on that chart are worth holding on to. First, the rates are small but not equal: they range about a hundredfold across genes. Much of that spread is size. A gene is a target, and a larger gene is a larger target, so a mutation is more likely to land in it. The Duchenne gene is one of the largest in the human genome, and it has one of the highest rates. Second, these per-gene rates come from adding up the rate per letter over all the letters of a gene. The rate per letter is far smaller, about $2.5 \times 10^{-8}$ per base per generation in people, measured from the differences between human and chimpanzee DNA [@nachman2000]. Multiply that tiny per-letter rate by the thousand or more letters of a gene and you arrive at the per-gene rates of the chart.

::: check chk:g1-11-rate-meaning
A gene has a mutation rate of $1 \times 10^{-5}$ per generation. In one sentence, say exactly what that number means. Does it mean the gene mutates once every hundred thousand years?
:::

::: check chk:g1-11-count-mutants
A gene mutates at a rate of $2 \times 10^{-5}$ per generation. In a population with 500,000 births in a generation, about how many children do you expect to carry a fresh mutation at that gene? Show how you get the number.
:::

::: check chk:g1-11-why-forward-larger
Why is the forward rate of a gene almost always larger than its reverse rate? Answer in terms of how many ways there are to break a gene and how many ways there are to mend it.
:::

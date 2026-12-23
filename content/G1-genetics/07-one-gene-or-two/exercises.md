---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For every cross ask first: is this a test of function (complementation) or a test of structure (recombination)?

::: exercise exr:g1-07-one-gene-or-two {level=1 kind=context}
Two pure-breeding mutant lines both have white flowers. You make the trans heterozygote and it has red flowers.

1. Do the two mutations complement?
2. Are they in the same gene or in different genes?
3. What would a white trans heterozygote have told you instead?
:::

::: exercise exr:g1-07-match-terms {level=1 kind=context}
Match each term to its meaning: complementation, complementation group, cistron, intragenic recombination, fine-structure map, deletion mapping.

1. The functional gene, marked out by the cis-trans test.
2. A set of mutations that all fail to complement one another.
3. Two mutations in one gene recombining to give a whole copy.
4. Placing a point mutation by crossing it against deletions of known extent.
5. Two mutations giving the normal phenotype together.
6. A map of the sites inside one gene, ordered by recombination.
:::

::: exercise exr:g1-07-cis-control {level=1 kind=context}
In a complementation test, the trans arrangement can give a normal or a mutant offspring, but the cis arrangement should always be normal.

1. Draw the cis and the trans arrangements for two mutations in one gene.
2. Explain why the cis offspring is normal whether the two mutations are in one gene or two.
3. Say what you would conclude if the cis offspring were mutant.
:::

::: exercise exr:g1-07-why-k12 {level=1 kind=context}
An rII mutant of phage T4 grows on strain B but not on strain K-12(λ); wild-type phage grows on both.

1. If you plate the offspring of a cross on strain B, what do the plaques count?
2. If you plate them on strain K-12(λ), what do the plaques count?
3. Why is counting on K-12(λ) the step that lets Benzer see extremely rare recombinants?
:::

::: exercise exr:g1-07-read-table {level=2 kind=data}
Five rII mutants, a to e, were tested in all pairs. A plus means complement, a minus means fail. The diagonal is left blank.

| | a | b | c | d | e |
| --- | --- | --- | --- | --- | --- |
| a | | - | + | - | + |
| b | - | | + | - | + |
| c | + | + | | + | - |
| d | - | - | + | | + |
| e | + | + | - | + | |

1. Sort the five mutants into complementation groups.
2. How many genes give this phenotype?
3. A sixth mutant, f, complements a, b and d but fails to complement c and e. Which gene is f in?
:::

::: exercise exr:g1-07-recombination-frequency {level=2 kind=computation}
Two rIIA mutants are crossed by infecting strain B. The offspring are plated on both strains. On strain B the count gives 400 million offspring; on strain K-12(λ) it gives 80 thousand wild-type plaques.

1. What fraction of the offspring are wild-type recombinants?
2. The double-mutant recombinants are made at the same rate but are not counted. Give the recombination frequency between the two sites.
3. A control plating of each mutant on its own on K-12(λ) gives a few hundred plaques. What are these, and why must you subtract them?
:::

::: exercise exr:g1-07-same-or-different-site {level=2 kind=context}
Two rIIB mutants, both failing to complement each other, are crossed. The cross gives no wild-type plaques on K-12(λ), far below the number seen for other pairs, and no more than the reversion background.

1. Are the two mutations at the same site or at different sites?
2. Explain, with a crossover, why no wild-type recombinant can form.
3. Does this result agree or disagree with the complementation test, which already put both mutations in rIIB?
:::

::: exercise exr:g1-07-order-sites {level=2 kind=computation}
Three mutant sites, 1, 2 and 3, lie in one cistron. The recombination frequencies between them are: 1 and 2, 0.02 per cent; 2 and 3, 0.05 per cent; 1 and 3, 0.07 per cent.

1. Put the three sites in order along the gene.
2. Which pair lies farthest apart?
3. A fourth site, 4, gives 0.03 per cent with site 2 and 0.05 per cent with site 1. Where does site 4 lie relative to sites 1 and 2?
:::

::: exercise exr:g1-07-deletion-place {level=2 kind=data}
A new point mutant, m, is crossed against five deletions, each removing a known run of the seven segments of a region. A plus means wild-type recombinants appeared; a minus means none did.

| Deletion | Segments removed | Result with m |
| --- | --- | --- |
| D1 | 1 to 2 | + |
| D2 | 1 to 3 | + |
| D3 | 1 to 4 | - |
| D4 | 4 to 7 | - |
| D5 | 6 to 7 | + |

1. In which segment does the site of m lie?
2. Explain how each result narrows the answer.
3. Why could you not place m this precisely with only D1, D2 and D5?
:::

::: exercise exr:g1-07-complementation-vs-recombination {level=2 kind=context}
Two tests can both bring two mutations together and both can give a normal result, yet they measure different things.

1. State what the complementation test measures and what recombination measures.
2. Two mutations in the same gene. Say what each test gives: do they complement, and can they recombine to wild type?
3. Explain why a pair of mutations can fail to complement and still give wild-type recombinants.
:::

::: exercise exr:g1-07-estimate-sites {level=3 kind=derivation}
Treat a gene as a line a few thousand base pairs long, and suppose recombination along it is even, with a total frequency of about 4 per cent from end to end.

1. Estimate the recombination frequency between two sites one base pair apart.
2. Benzer could detect recombinants down to about one in a hundred million. Show that this resolution is smaller than one base pair.
3. Estimate how many separable sites such a gene could hold, and say what this implies for the size of the recon and the muton.
:::

::: exercise exr:g1-07-design-deletions {level=3 kind=context}
You have a new gene, not yet mapped, and a large collection of point mutants in it, all failing to complement one another. You want to map them without crossing every pair.

1. Which mutants would you first pick out from the collection to use as rulers, and how would you recognise them?
2. Describe a set of deletions that would let you place any point mutant in a small segment with only a handful of crosses.
3. After a mutant is placed in a segment, how would you find its exact order among the few sites in that segment? Why is it worth doing the two steps in this order?
:::

::: exercise exr:g1-07-gene-is-line {level=3 kind=context}
Before Benzer, the gene was often drawn as a point: the smallest thing that could mutate, recombine and carry a function, all the same size.

1. Name the three units Benzer defined, and give the size of each in base pairs.
2. Explain which of the three the old point-gene matched, and in what way the point picture was wrong about the other two.
3. State, in two or three sentences, the picture of the gene that Benzer's work left in place of the point.
:::

---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where you count chromosomes, keep the sisters and the homologues clear in your mind, and ask of each result: could a real cell do this?

::: exercise exr:dog-gametes {level=1 kind=computation}
A dog has 39 pairs of chromosomes in its body cells.

1. How many chromosomes are in a body cell of a dog?
2. How many are in a dog's egg or sperm?
3. How many are in the body cell of a puppy after two dog gametes join?
:::

::: exercise exr:which-separates {level=1 kind=context}
For each step below, say whether it happens in meiosis I, in meiosis II, in both, or in neither.

1. Homologues pair as bivalents.
2. Sister chromatids separate.
3. Whole pairs separate.
4. The DNA is copied.
:::

::: exercise exr:count-gametes-four {level=1 kind=computation}
A made-up fish has 4 pairs of chromosomes.

1. From independent assortment alone, how many different gametes can it make?
2. A made-up frog has 13 pairs. How many for the frog?
3. Each extra pair multiplies the number by what?
:::

::: exercise exr:friend-says-half {level=1 kind=context}
A friend says: "Meiosis cuts every chromosome in half, so each gamete gets half of each chromosome." Answer in three sentences. Say what is really halved, what stays whole, and what a gamete really gets from each pair.
:::

::: exercise exr:twins {level=1 kind=context}
Two children have the same mother and the same father, but they are not identical twins. Name the two steps of meiosis that make them different, and say in one line what each step mixes.
:::

::: exercise exr:read-crossovers {level=1 kind=data}
@fig:crossover-counts gives the mean number of crossovers per meiosis in human sperm cells and egg cells.

1. Read off both numbers.
2. How many times as many does an egg cell make as a sperm cell?
3. With 23 bivalents and about 49 crossovers in a sperm cell, how many crossovers does a bivalent make on average? Is this more or less than the one that every pair must make?
:::

::: exercise exr:why-one-egg {level=2 kind=context}
In a woman one meiosis gives one egg and three small polar bodies. In a man one meiosis gives four sperm.

1. Why is it useful for the egg to keep almost all the cytoplasm?
2. Do the polar bodies get a fair share of the chromosomes? Say what each cell gets.
3. Does this difference change the number of chromosomes in the egg? Explain.
:::

::: exercise exr:nondisjunction-two {level=2 kind=context}
Nondisjunction can happen in meiosis I, when a pair fails to separate, or in meiosis II, when the sisters fail to separate.

1. For a nondisjunction of chromosome 21 in meiosis I, how many copies of 21 does each of the four cells carry?
2. For a nondisjunction in meiosis II of one cell, how many copies does each of the four cells carry?
3. In both cases, how many copies does a child start with if an affected gamete joins a normal one?
:::

::: exercise exr:why-21 {level=2 kind=context}
Trisomy of chromosome 21 is seen at birth, but trisomy of chromosome 1 almost never is. Chromosome 1 is the largest human chromosome and chromosome 21 the smallest.

1. Use the idea of gene dose to explain why a third copy of a large chromosome is worse than a third copy of a small one.
2. Why does this mean trisomy 21 is the most common trisomy seen at birth, even though 21 is no more likely than any other to miss its separation?
3. Would you expect trisomy of the sex chromosomes to be more or less often survived than trisomy 1? Give your reason.
:::

::: exercise exr:mother-age {level=2 kind=data}
Invented numbers, in the shape of the real trend, for the chance of trisomy 21 at birth against the age of the mother.

| Mother's age | Chance of trisomy 21 at birth |
| --- | --- |
| 25 | 1 in 1,250 |
| 30 | 1 in 940 |
| 35 | 1 in 350 |
| 40 | 1 in 85 |
| 45 | 1 in 30 |

1. By what factor does the chance rise from age 25 to age 45?
2. A woman's egg cells begin meiosis before she is born and pause for years. Use this to explain why the chance rises with age, when sperm are made fresh all through life.
3. Why does the chapter still give one overall figure, one birth in 707, when the chance depends so strongly on age?
:::

::: exercise exr:mitosis-meiosis-table {level=2 kind=context}
Without looking back at @cmp:mitosis-meiosis, fill in a table of your own with these rows for mitosis and for meiosis: rounds of DNA copying, number of divisions, do homologues pair, number of cells made, chromosome sets in each cell, are the cells alike. Then check it against the chapter.
:::

::: exercise exr:combinations-grandparents {level=2 kind=computation}
Ignore crossing over for this problem.

1. A human cell makes $2^{23}$ kinds of gamete from the line-up alone. Write this number out.
2. Two parents together give $2^{46}$ mixes in a child. Write this as a power of ten, to one figure.
3. There are about 8 billion people alive. Is $2^{46}$ larger or smaller than this, and by about what factor?
:::

::: exercise exr:bivalent-count {level=3 kind=computation}
A cell is in the middle of meiosis I, with its bivalents lined up, in an animal with 6 pairs of chromosomes.

1. How many chromosomes, how many chromatids and how many bivalents are at the middle?
2. The cell finishes meiosis I. How many chromosomes and how many chromatids are in each daughter cell?
3. The cell finishes meiosis II. How many chromosomes and how many chromatids are in each of the four cells?
:::

::: exercise exr:model-run {level=3 kind=data sim=assort}
Run the simulation `assort` for a cell with 23 pairs.

1. Run it 1,000 times and count how many of the 1,000 gametes are repeats of an earlier one. Explain the result using $2^{23}$.
2. Lower the number of pairs until repeats become common within 1,000 runs. About how many pairs is that?
3. Switch crossing over on. Why do repeats now almost never happen, even for a small number of pairs?
:::

::: exercise exr:design-karyotype {level=3 kind=context}
A laboratory stains and photographs the chromosomes of a cell, then sorts them into a karyotype like @fig:karyotype.

1. What would the karyotype of a person with trisomy 21 look like? Say exactly what differs from the usual one.
2. Could this method tell a nondisjunction in meiosis I from one in meiosis II? Say why or why not.
3. Name one thing this method cannot tell you about a chromosome, even though it shows its size and shape.
:::

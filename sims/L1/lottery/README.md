# lottery

The simulation of L1, Chapter 13. In a forest a tree dies, and a seedling of a neighbour takes its place by lot. No species is better than another. What becomes of the number of species?

## The model

The forest has room for J trees. At each step one tree dies, and each tree has the same chance to be the one. A seedling takes its place at once. Its parent is one of the other J - 1 trees, each with the same chance. With the chance `-outside` the seed comes from outside instead, where all the species of the start are equally common.

No species has an advantage, so the mean share of a species over many forests stays the same. In each one forest the shares wander. With no seeds from outside, species are lost one after another, and none comes back. Pick two trees at random. The chance that they belong to different species falls by the factor 1 - 2/(J (J - 1)) at each death, on average.

This is the neutral idea of ecology in its smallest form. The same mathematics describes alleles that drift. The numbers are made up: 500 trees, 10 species with 50 trees each, and one tree in 100 dies each year. One seed gives one result.

## Run

```sh
cd sims
go run ./L1/lottery -out L1/lottery/out
```

Flags: `-trees` (500), `-species` (10), `-outside` (0), `-years` (10000), `-forests` (4000), `-seed` (1) and `-out`. With no `-out`, the program prints one line.

## Output

- `forest.csv`: the trees of each species in one forest, at 101 times.
- `forests.csv`: the means over all forests, beside the exact values.
- `ranks.csv`: the trees of the most common species at the end, of the second, and so on.
- `summary.json`: the main numbers.

After 10,000 years species 1 has 51.3 trees on average over 4,000 forests, with a standard error of 1.4. The exact mean is 50, as at the start. In each one forest much has changed. Of the 10 species, 4.25 are left on average (exact: 4.23). Two trees differ with the chance 0.606 (exact: 0.604), and at the start it was 0.902. It takes 17,294 years to halve this chance. The most common species has 257 trees on average, more than half of the forest.

In the first forest 5 species are left, with 172, 162, 111, 42 and 13 trees. Each of them had 50 trees at the start, and nothing made one better than another.

## Tests

The seeds are fixed. The limit is 4 standard errors, unless a line says something else.

- For each of the 243 forests of 5 trees with 3 species, in fractions with no rounding: over all deaths and all parents the mean number of trees of each species does not change, and the chance that two trees differ falls to 9/10.
- Over 2,000 forests, with and with no seeds from outside, the trees of a species, the chance that two trees differ and the number of species left have their exact means.
- The step by step rule agrees with the closed form (1 - 2/(J (J - 1)))^deaths.
- A species with a quarter of the trees is the last one left in a quarter of 10,000 forests.

## Things to change

- Run `-outside 0.01`. When one seed in 100 comes from outside, 9.16 species are left on average, and the chance that two trees differ comes to rest near 0.76.
- Run `-trees 100`. In a small forest luck counts for more: after the same 10,000 years 1.37 species are left on average.
- Run `-seed 2`. Species 1 has 51.6 trees on average, and 4.21 species are left.

## What the model leaves out

Real species differ in light, water, soil and enemies, and these differences can keep a rare species from being lost. A seed here can come from any tree of the forest, while most real seeds fall close to their parent. A new tree is full grown at once. No new species comes into being. So the program does not say that a real forest works by lot. It shows what luck does when nothing else is at work.

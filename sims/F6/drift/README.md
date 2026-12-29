# drift

The simulation of F6, Chapter 12. No copy of a gene on an island is better than another. In the end all copies come from one copy of the start. Why, and which one?

## The model

An island has 16 copies of a gene. Each copy is one agent. It knows two things: its founder, that is the copy of the start that it comes from, and if it is the variant or not. Four of the 16 founders are the variant.

To make the next generation, each of the 16 new copies takes one old copy at random and becomes like it. An old copy can be taken twice or not at all. A founder with no copies left never comes back. So the number of founders falls until one is left.

No founder is better than another, so each of the 16 is the last one with the same chance, 1/16. The variant has 4 founders. So it wins with the chance 4/16, its share at the start.

This program is not `E1/drift-beads`. That one counts the red beads in a bag and nothing more, with the package `lib/wf`. Here each copy is an agent of its own, and the founders show where the chance of the variant comes from.

## Run

```sh
cd sims
go run ./F6/drift -out F6/drift/out
```

Flags: `-copies` (16), the number of copies on an island; `-variants` (4), how many of them are the variant at the start; `-islands` (10000); `-seed` (20270101); and `-out`. With no `-out`, the program prints the result and writes no file.

## Output

- `result.txt`: one island as rows of letters, one letter for each founder, and then the counts of all islands.
- `island.csv`: each copy of this one island in each generation, with its founder.
- `means.csv`: for each generation, the mean share of the variant, and the islands where it is lost or fixed.
- `founders.csv`: on how many islands each founder was the last one.
- `summary.json`: the main numbers.

| | Result | Expected |
| --- | --- | --- |
| Islands where the variant is fixed, of 10,000 | 2,486 | 2,500 |
| Mean share of the variant after 200 generations | 0.2486 | 0.25 |
| Islands for each founder | from 597 to 669 | 625 |

On the island that the program prints, founder f is the only one left in generation 22. The mean time over all islands is 29.4 generations.

## Tests

- For islands of 3 and 4 copies, the test makes all possible draws of one generation. The mean number of variants does not change.
- The variant is fixed with a chance equal to its share at the start: for 1 of 10, 5 of 10, 4 of 16 and 15 of 20 copies, with 10,000 islands each. The result may be off by 4 standard errors, at most 0.02. The mean share stays within the same limit in each generation.
- Each of 16 founders wins on about the same number of islands.
- The mean time until one founder is left agrees with an exact calculation that looks back in time. For 2 copies it is 2 generations.
- A founder that is lost never comes back.

## Things to change

- Run it with `-variants 1`. A new variant on a single copy wins on 669 of the 10,000 islands, and on all others it is lost.
- Run it with `-copies 32 -variants 8`. The share at the start is the same, and the variant wins on 2,483 islands. But it takes longer: 60.7 generations in the mean and not 29.4.
- Run it with other seeds and look only at the island with the letters. Often another founder wins.

## What the model leaves out

It has no selection, no new variants and no animals that come from other islands. The number of copies never changes. All copies are replaced at the same time, and in a real population old and young live side by side. Two copies sit in one animal, and the program does not keep them together.

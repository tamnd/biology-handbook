# assort

A cell with 23 pairs of chromosomes makes gametes. Each pair sends one of its two members to a gamete, and either member can go, on its own. So a gamete is one of 2^23 line-ups, over eight million. This program deals the pairs into gametes many times over and counts how often a gamete repeats. It shows why two gametes from one person are almost never the same, and why crossing over makes them more different still. It is the simulation of C1, Chapter 14.

## The model

Independent assortment is the first mixing. For each pair the program throws a fair coin: the mother's member goes to the gamete, or the father's. With n pairs this gives 2^n equally likely line-ups. The key of a gamete is the list of these choices, so two gametes share a key only when they made the same choice for every pair.

Crossing over is the second mixing. When it is switched on, each chromosome in the gamete is no longer a whole member of one parent but a patchwork of the two. The program starts the chromosome from the chosen member, then draws a Poisson count of crossover points along it and swaps the parent from each point to the far end. A chromosome can be cut at any of 64 places, so the number of possible gametes climbs far past 2^n. Two gametes now share a key only when every chromosome matches at every place, which almost never happens.

The count of repeats in a run of draws follows the birthday rule. With S equally likely gametes and r draws, the number expected to repeat is r minus S times (1 minus (1 minus 1/S) to the power r). The program prints this expected count beside the simulated one so the two can be compared.

## Run

```sh
cd sims
go run ./C1/assort -out C1/assort/out
```

Flags: `-pairs` (23, the number of chromosome pairs for the one line summary), `-runs` (1000, the number of gametes to draw), `-cross` (off, switch crossing over on), `-rate` (1.5, the mean number of crossovers on a chromosome), `-seed` (the seed of the random numbers) and `-out` (the output folder). With no `-out`, the program prints a one line summary for the pairs given.

## Output

- `repeats.csv`: for 1 to 23 pairs, the number of line-ups 2^n, the number of draws, the count of repeats with crossing over off, the count with it on, and the count expected by chance with it off. The simulated count without crossing over stays close to the expected one. The count with crossing over falls to zero within a few pairs.
- `summary.json`: the 23 pair cell of the text, where repeats are zero with crossing over off or on, and the largest number of pairs at which half or more of the draws repeat. That number is near the point where 2^n falls to the number of draws, about 9 or 10 pairs for 1,000 draws.

## What the model leaves out

The model treats the two members of a pair as equally likely and each pair as free of the others, which is what independent assortment means. It does not place genes on the chromosomes, so it cannot show linkage, where genes close together travel as a group. The crossover count is a plain Poisson draw with no interference, so it does not hold crossovers apart as a real chromosome does. The 64 places along a chromosome are a device to make a patchwork, not a map of real distances.

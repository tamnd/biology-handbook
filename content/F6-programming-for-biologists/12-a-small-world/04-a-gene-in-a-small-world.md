---
title: A gene in a small world
---

Six lizards live on a small island that we have made up. Each of them has two copies of a certain gene, one from its mother and one from its father. So the island holds 12 copies. A [[gene>]] is a piece of [[dna>]], the long molecule on which a cell keeps its instructions, and it is copied again each time an animal has young. What happens to the 12 copies if none of them is better than another?

Keep only the copies. Each one is an agent, and all it has is a letter, from a to l, that names its family. The number of copies stays 12. Each new copy comes from one of the 12 old copies, drawn by chance, each with the same chance.

Do it by hand with four copies, a, b, c and d, in the places 0 to 3. You draw four times a number from 0 to 3 and get 1, 3, 1 and 0. The new copies are b, d, b and a. One family has doubled, two are as large as before, and c is gone.

```go file=examples/F6/c12gene/main.go region=next
// nextGeneration draws each new copy from the copies of now.
func nextGeneration(now []string, rng *rand.Rand) []string {
    next := make([]string, len(now))
    for i := range next {
        next[i] = now[rng.IntN(len(now))]
    }
    slices.Sort(next)
    return next
}
```

`next[i] = now[rng.IntN(len(now))]` is the whole rule: draw a place, and take over the letter that stands there. `slices.Sort` puts equal letters side by side. That is only for the eye.

The program goes on until one letter is left. The command `| head -6` shows only the first lines of its output.

```text file=examples/F6/c12gene/session.txt region=run
$ go run . | head -6
seed 1
 0  a b c d e f g h i j k l
 1  b b d d e g j k k l l l
 2  b b b b d d e e g k l l
 3  b b b b b d e e g k k l
 4  b b b b b b d e e e l l
```

After one generation five of the twelve letters are gone: a, c, f, h and i. @fig:f6-12-gene shows the whole run.

::: figure fig:f6-12-gene {fig=f6-12-gene width=1 alt="Seventeen columns of twelve circles with letters, generations 0 to 16. Column 0 has the letters a to l, column 16 only the letter b. A line joins each copy to its parent. Strong lines lead from the last column back to the one b of column 0."}
Twelve copies of a gene through 16 generations, from the program with the seed 1. A line joins each copy to the copy that it came from. The strong lines go back from the last generation to one copy of the start.
:::

In generation 16 every copy is a b, and all 12 come from one copy of the start. The letter b did nothing to earn this. With the seed 2 the letter a is left after 12 generations, and with the seed 3 it is k after 20. The seeds 1 to 10 took from 10 to 20 generations.

A letter that is lost never comes back, and nothing makes a new one. So the number of letters can fall and cannot rise. How close it was: the letter l has one copy in generation 8, four in generation 10, and none at the end.

::: remark rem:f6-12-drift-in-words (The name of it)
When the share of a gene variant changes only by the chance of who leaves copies, this is [[genetic-drift>]]. A variant that makes no difference to its owner is a [[neutral-variant>]]. When only one variant is left, that is [[fixation>]]. Volume E1 does the same with beads from a cup.
:::

## Ten thousand islands

Now let there be two spellings of the gene. Of the 12 copies, 3 have the new spelling, the variant, and 9 the old one. Both work equally well. The share of the variant is $3/12 = 0.25$. What will it be in the next generation?

It can be anything from 0 to 1. So ask for the mean over many islands. For this the program needs no letters. It is enough to know how many of the $m$ copies are of the variant, $k$.

```go file=examples/F6/c12share/main.go region=copies
// nextCount draws m new copies out of m old ones, of which k are
// the variant, and counts the variants among the new copies.
func nextCount(k, m int, rng *rand.Rand) int {
    count := 0
    for range m {
        if rng.IntN(m) < k {
            count++
        }
    }
    return count
}
```

A draw from the numbers 0 to $m - 1$ is less than $k$ in $k$ of $m$ cases. So `rng.IntN(m) < k` is true with the chance $k/m$. The program runs 10,000 islands for 100 generations.

```text file=examples/F6/c12share/session.txt region=run
$ go run .
seed 1, 10000 worlds, 3 of 12 copies
generation  mean share  lost  fixed
         0      0.2500     0      0
         1      0.2497   311      0
         5      0.2540  3191     85
        10      0.2575  5008    648
        20      0.2559  6591   1702
        50      0.2527  7408   2454
       100      0.2525  7474   2524
```

"Lost" counts the islands without the variant, and "fixed" those that have nothing else. After 100 generations only 2 islands are undecided. All others have gone to one side or the other. And yet the mean share over all of them has hardly moved from 0.25.

This is no accident of the seed, and here is the proof.

::: proposition prop:f6-12-neutral-mean (The mean share of a neutral variant stays)
A population has $m$ copies of a gene, $m \ge 1$, and $k$ of them are of the variant. Each copy of the next generation takes one of the $m$ copies at random, each with the same chance. Then the mean share of the variant in the next generation is $k/m$, the share of today.
:::

::: proof
Look at one new copy. It takes each of the $m$ old copies with the same chance, and $k$ of these are of the variant. So it is of the variant with the chance $k/m$.

Write 1 for a new copy of the variant and 0 for another one. The mean of this number is $k/m$. The new number of variants is the sum of $m$ such numbers. The mean of a sum is the sum of the means, so it is $m \times k/m = k$. Divide by the $m$ copies: the mean share is $k/m$.
:::

The proof does not say that the share stays. On a single island it jumps up and down, and only the mean stays. And it needs the same chance for each copy. If one variant were better at leaving copies, the first step would be false.

There is more in it. In the end every island has the share 0 or 1. The mean of these zeros and ones is still 0.25, so one island in four must have the share 1. For a neutral variant the chance to be fixed is its share at the start. Here it is $3/12$, and the program counted 2,524 of 10,000.

::: check chk:f6-12-single-copy
Change one line: `start = 1`. A new variant has turned up on a single copy. In how many of the 10,000 islands do you expect it to win? What does this say about the fate of most new neutral variants?
:::

::: simulation sim:f6-12-drift (Sixteen founders, and one is left) {sim=drift}
In the program `drift` each copy of a gene is an agent. An island has 16 copies, and 4 of them are a variant that makes no difference. Each copy knows its founder, the copy of the start that it comes from. In each generation all 16 new copies take one old copy at random and become like it. On the first island one founder is left in generation 22, and it is not one of the variant. Then the program runs 10,000 islands. The mean share of the variant starts at 0.25, and after 200 generations it is 0.2486. On 2,486 islands the variant is fixed, and 2,500 are expected. The founders show why. None of them is better than another, so each is the last one on about $10000/16 = 625$ islands. The program counted from 597 to 669. The variant has 4 founders of 16, so it wins on about 4 islands of 16. It takes 29.4 generations in the mean until one founder is left. The program writes its tables to `sims/F6/drift/out/`.

*What it leaves out.* No new variant turns up, no copy comes from another island, and the number of copies never changes. All copies are replaced at the same time. On a real island old and young animals live side by side.

*What to change.* In the folder `sims`, run `go run ./F6/drift -variants 1`. A variant that starts on a single copy wins on 669 of the 10,000 islands. Then run it with `-copies 32 -variants 8`, an island of twice the size with the same share. Before you look, say what happens to the number of islands where the variant wins, and what happens to the time.
:::

::: check chk:f6-12-larger-island
An island has 1,200 copies, 300 of them of the variant. What is the chance of fixation, and what will differ from the island with 12 copies?
:::

---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Count steps on paper before you run anything. The times in the problems are made up unless the problem says otherwise.

::: exercise exr:f6-13-slide-by-hand {level=1 kind=computation}
The word `AAT` slides along `AAAAAAAT`. How many comparisons does `findWord` make before it returns, and which place does it give? Why does this genome cost more than one with mixed letters?
:::

::: exercise exr:f6-13-count-the-rounds {level=1 kind=computation}
What does each program print for `n := 10`? Work it out by hand.

1. `s := 0`, then `for range n { s++ }`, then `for range n { s++ }`, then `fmt.Println(s)`.
2. `s := 0`, then `for range n { for range n { s++ } }`, then `fmt.Println(s)`.
3. `s := 0`, then `for i := range n { for range i { s++ } }`, then `fmt.Println(s)`.

And what for `n := 20`?
:::

::: exercise exr:f6-13-doubling-time {level=1 kind=estimation}
Program A walks once along a list. Program B compares each value with each other. Program C looks up one word by binary search. For 10,000 values they need 2 s, 2 s and 0.02 ms. Estimate the three times for 20,000 values, and for a million.
:::

::: exercise exr:f6-13-which-tool {level=1 kind=context}
Walk, sorted list, or map? Choose for each task and give a reason.

1. Find the heaviest of 344 penguins.
2. Say for each of a million reads whether it stands in a table of known sequences.
3. Find the name in a list that comes next after "Panthera" in the alphabet.
4. Look for one word in one short text, once.
:::

::: exercise exr:f6-13-longest-part {level=1 kind=computation}
A program needs 200 s: 20 s for reading, 30 s for cleaning, 140 s for a loop over all pairs, and 10 s for the picture. Which part would you change first? What is the shortest time that the whole program can reach if you change only this part? What if you change only the picture?
:::

::: exercise exr:f6-13-stranger-program {level=2 kind=data}
A stranger's program contains this function. In the program `a` holds the plants of a garden and `b` those of a park, and no list names a plant twice.

```go file=examples/F6/c13sol3/main.go region=stranger
func f(a, b []string) int {
    n := 0
    for _, x := range a {
        for _, y := range b {
            if x == y {
                n++
            }
        }
    }
    return n
}
```

1. What does the function find out? Give it and its boxes better names.
2. How many comparisons does it make for two lists with 40,000 names each?
3. Write a version that makes about 80,000 steps.
4. Which line of your version would give a wrong count if `b` named a plant twice? Would the version of the stranger be right?
:::

::: exercise exr:f6-13-missing-words {level=2 kind=data}
A colleague writes a binary search with two small changes against @sec:a-better-place-to-look. The first line is `low, high := 0, len(list)-1`, and the last one in the loop is `high = middle - 1`. The loop still begins with `for low < high`. It returns `true` or `false`.

1. Try it by hand for each of the seven words `AC`, `CA`, `CC`, `GT`, `TA`, `TG`, `TT` in this order. Which words does it miss?
2. Say in one sentence what goes wrong.
3. Repair it with one character.
4. Which test would have found the fault?
:::

::: exercise exr:f6-13-all-places {level=2 kind=computation}
Change the walk so that it gives a slice with all places of a word, and not only the first. Which places does it give for `ATA` in `GATTACAGATATA`? Does the order of growth change?
:::

::: exercise exr:f6-13-extra-reads {level=2 kind=computation}
Sort the reads first. Then equal reads are neighbours. Write a function that counts how many of the 1,000 reads repeat a read before them in the sorted list. The answer is 324. How does it fit with the 3,291 pairs of @sec:count-the-steps-of-a-program? (A hint for a small case: `ACG`, `ACG`, `ACG`.)
:::

::: exercise exr:f6-13-word-length {level=2 kind=data}
How long must a word be to have one place in the genome? A program counted, for the genome of lambda, how many different words of each length there are, and how many of them stand at one place only.

```text file=examples/F6/c13sol4/session.txt region=run
$ go run . lambda.fasta lambda-reads.fastq
length  words  at one place
     4    256      0
     6   4053     86
     8  30349  18679
    10  46378  44344
    12  48330  48169
    16  48487  48487
    25  48478  48478
```

1. How many different words of 4 letters are possible? And of 8 letters? Compare with the table.
2. Which length would you choose for a table of lambda, and why not 25?
3. Estimate the shortest useful length for the human genome with about 3.1 billion letters. Use that 4 multiplied by itself 16 times is about 4.3 billion.
:::

::: exercise exr:f6-13-shared-map {level=2 kind=context}
A friend counts the species in 8 files with 8 goroutines. All of them do `counts[name]++` on one map. Usually it works. Once it stopped with an error, and once the sum was too small. The friend asks: "Can I run it again until it works?" Answer in three or four sentences, and draw a repair with boxes and arrows.
:::

::: exercise exr:f6-13-four-thirds {level=2 kind=derivation}
In a genome with letters at random, each letter fits with a chance of 1/4. Show that a word that does not occur needs about 4/3 comparisons at each place. The program for @fig:f6-13-growth counted 1,333,320 comparisons for a million letters. Does it agree?
:::

::: exercise exr:f6-13-read-a-benchmark {level=2 kind=data}
Read these two results of a benchmark. (They are made up.)

| Name | Rounds | Time for one round |
| --- | --- | --- |
| `BenchmarkOld-8` | 1,200 | 1,000,000 ns/op |
| `BenchmarkNew-8` | 1,260 | 950,000 ns/op |

Is the new program faster? What would you do before you say so in a report? The new one has 60 lines more. Would you take it?
:::

::: exercise exr:f6-13-your-own-clock {level=3 kind=data}
Take a program that you wrote for an earlier chapter, and that reads a file.

1. Write down your guess: which part takes the longest time?
2. Put a clock around each part, run it five times, and make a table with the median and the range of each part.
3. Work out the largest gain that each part can give.
4. Decide: is there something to do? If so, change one thing, keep the old version as a test, and measure again.
:::

::: exercise exr:f6-13-table-and-growth {level=3 kind=computation}
Write a program that measures the walk and the table for random genomes of 1,000, 10,000, 100,000 and 1,000,000 letters. For each size, take 20 random words of 25 letters, and measure the time of the walk, of making the table, and of the look-ups. Draw the times against the length, with both axes logarithmic. From which number of words on does the table pay?
:::

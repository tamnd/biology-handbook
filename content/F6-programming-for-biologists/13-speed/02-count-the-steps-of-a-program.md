---
title: Count the steps of a program
---

At a small party each guest greets each other guest with a clink of glasses. With 4 guests you hear 6 clinks. With 8 guests there are 28, and with 16 there are 120. The room has four times as many people as at the start, and twenty times as much noise.

Programs have such parties too. Some of our 1,000 reads are the same, letter for letter. That can happen when one piece of DNA was copied before it was read. This matters to a biologist, because ten copies of one piece are not ten witnesses. So here is a question for a program: how many pairs of reads are the same?

By hand you would take the first read and lay it aside. Then you take the second and compare it with the first. The third is compared with the two before it, and so on.

```go file=examples/F6/c13pairs/main.go region=pairs
// samePairs compares each read with each read before it.
func samePairs(reads []string) (same, steps int) {
    for i := range reads {
        for j := range i { // j takes the values 0 to i-1
            steps++
            if reads[i] == reads[j] {
                same++
            }
        }
    }
    return same, steps
}
```

This is a loop in a loop. Here is what the machine does with the first four reads.

| `i` | values of `j` | comparisons in this round | `steps` afterwards |
| --- | --- | --- | --- |
| 0 | none | 0 | 0 |
| 1 | 0 | 1 | 1 |
| 2 | 0, 1 | 2 | 3 |
| 3 | 0, 1, 2 | 3 | 6 |

The loop of `j` gets longer with each read. For $n$ reads the sum is $0 + 1 + 2 + \dots + (n-1)$, and this is $n(n-1)/2$. @fig:f6-13-pairs shows why: each of the $n$ reads has a line to $n-1$ others, and each line was counted from both of its ends.

::: figure fig:f6-13-pairs {fig=f6-13-pairs width=1 alt="Three circles of dots, each dot joined with each other dot by a line. (a) 4 reads, 6 pairs. (b) 8 reads, 28 pairs. (c) 16 reads, 120 pairs. The third circle is almost filled with lines."}
Each line is one comparison. Twice as many reads give about four times as many lines.
:::

The program was run with the first 125 reads, then with 250, 500 and 1,000.

```text file=examples/F6/c13pairs/session.txt region=run
$ go run . lambda-reads.fastq
 125 reads   7750 pairs, 22 the same
 250 reads  31125 pairs, 133 the same
 500 reads 124750 pairs, 711 the same
1000 reads 499500 pairs, 3291 the same
map: 1000 questions, 3291 the same
```

Read the middle column from top to bottom. Each time the reads double, and each time the pairs grow about four times. A million reads would need half a million million pairs. (The last line belongs to @sec:a-better-place-to-look.)

And the biology? There are 3,291 equal pairs, but this does not mean 3,291 strange reads. One read stands in the file 59 times, and these copies make $59 \times 58/2 = 1711$ pairs among themselves. A count of pairs grows in the same way as the noise of the party. So say what you counted.

## A name for the method, a name for the growth

::: definition def:f6-13-algorithm (Algorithm)
An **algorithm** is a method that solves a task in steps, written so exactly that a person or a machine can follow it without a guess. One algorithm can be written as many programs, in many languages.
:::

"Slide the word along the genome" is an algorithm. "Compare each read with all reads before it" is another. The seconds of a program depend on the computer, the language and the other work of the machine. The number of steps belongs to the algorithm and the data.

::: definition def:f6-13-order-of-growth (Order of growth)
The **order of growth** of an algorithm says how the number of its steps grows when the data grow. It keeps the shape of the growth, such as "ten times the data, a hundred times the steps", and leaves out the constant factors.
:::

The search of @sec:a-program-that-runs-all-night grows in step with the genome: ten times the letters, about ten times the steps. The search for equal pairs grows with the square of the number of reads: ten times the reads, about a hundred times the steps. In books you will find the names $O(n)$ and $O(n^2)$ for these two shapes.

To find the shape, look at the loops. One loop along the data gives $n$. A loop in a loop, both along the data, gives $n^2$. Two loops one after the other still give $n$, because the steps add up. Watch for loops that hide in a function: a call of `findWord` looks like one line, and it walks along the genome.

::: check chk:f6-13-four-rounds
A program for 200 birds compares the song of each bird with that of each other bird, once for each pair. How many comparisons does it make? And for 400 birds?
:::

::: check chk:f6-13-which-shape
One program finds the longest of $n$ reads. Another one finds the two reads that differ in the fewest letters. Say for each how the steps grow with $n$.
:::

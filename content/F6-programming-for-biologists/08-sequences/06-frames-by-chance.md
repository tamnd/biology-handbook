---
title: Frames by chance
---

Take a bag with four kinds of beads, equally many of each, and draw beads one after another to write a text. How long are its open frames?

Of the 64 codons 3 are stops, and in this text all codons are equally common. So from one stop to the next there are on average $64/3 \approx 21.3$ codons, the last one a stop. That is short. A row of 100 codons with no stop must miss the stop a hundred times one after another.

::: example ex:f6-08-hundred-misses (A hundred misses)
The chance that one codon is not a stop is $61/64$. The codons of the text do not depend on each other, so the chance of a row of 100 codons with no stop is
$$ \left(\frac{61}{64}\right)^{100} \approx 0.0082, $$
which is about 1 in 120. For 200 codons the chance is the square of this, about 1 in 15,000.
:::

One in 120 looks small. But there are thousands of places where a frame can open, so some long frames will come by chance. How many?

## Shuffle the virus

Volume F4 has the tool for this, in Chapter 9. To see what chance can do, destroy the thing that you are looking for, keep everything else, and measure again. Here we shuffle the letters of the genome. The counts of A, C, G and T stay the same, and each message is gone. We do it many times, and count the long open frames each time. This is a [[null-distribution]], as for the labels of an experiment.

The program turns the text into a `[]byte`, so that letters can change places. The package `math/rand/v2` comes in Chapter 11, Dice. For now one sentence is enough: `random.Shuffle` goes through the row and swaps letters at random, and the function between its brackets says how to swap two of them.

```go file=examples/F6/c08chance/main.go region=shuffle
random.Shuffle(len(letters), func(i, j int) {
    letters[i], letters[j] = letters[j], letters[i]
})
```

After each shuffle the program counts the open frames in all six readings. The column "shuffled" is the mean of a thousand shuffles.

```text file=examples/F6/c08chance/session.txt region=run
$ go run . lambda.fasta
1000 shuffles, seed 8
codons  lambda  shuffled
    50     186    106.86
   100      67      9.55
   150      42      0.88
   200      30      0.08
   300      12      0.00
```

Read the line for 100 codons. The phage has 67 frames, and a shuffled phage has between 9 and 10 on average. So a limit of 100 codons lets some frames of chance through, and most of the 67 need another explanation. At 200 codons the phage has 30, and chance gives one in about a dozen shuffles. At 50 codons chance gives more than half of what you see. @fig:f6-08-chance-lengths draws the two columns for all limits.

::: figure fig:f6-08-chance-lengths {fig=f6-08-chance-lengths width=0.9 alt="A chart of the number of open frames, on a scale of powers of ten, against the limit from 0 to 600 codons. The dots for the shuffled genome fall on a nearly straight line, from about 1,100 at zero through 10 at 100 codons to 0.001 at 280. The dots for the phage begin in the same way and then bend away upwards."}
How many open frames are at least so long, in the phage and in its shuffled letters. Each step up the scale is ten times as many.
:::

The phage leaves the line of the shuffled dots between 40 and 60 codons. To the right of that place something other than chance keeps stops away.

::: simulation sim:f6-08-frames (How long chance can go with no stop) {sim=frames}
The program `frames` writes DNA by chance, with the four bases equally common. First it starts to read 10,000 times and counts the codons up to and with the first stop. The mean is 21.54, and the exact value is $64/3$, about 21.33. Only 98 of the 10,000 readings have no stop in their first 100 codons. Then the program writes 100 random strands of 48,502 letters, as long as the genome of phage lambda, and looks for open frames in all six ways to read. The first strand has 14 open frames of 100 codons or more. The mean of the 100 strands is 9.86, and the exact mean is 9.74. Frames of 200 codons or more are rare. The exact mean is 0.08 in a strand, so you have to search about 13 strands to find one. The real phage has 67 open frames of 100 codons or more, and the longest has 1,132 codons. The program writes its tables to `sims/F6/frames/out/`.

*What it leaves out.* In real DNA the letters depend on their neighbours, and the share of G and C changes along the genome. A random strand has no genes, so it also has no frames that are the shadow of a gene on the other strand.

*What to change.* In the folder `sims`, run `go run ./F6/frames -gc 30`, for DNA with 30 letters G or C in 100. The first stop now comes after 12.71 codons in the mean, and the exact mean is 0.39 open frames of 100 codons or more in a strand. Then run it with `-gc 70`. Before you look, say if a limit of 100 codons is still a good one to find genes.
:::

## What the shuffle cannot say

Remember the frame of 564 codons on the wrong side of the gene *J*. In a thousand shuffles nothing comes near it, so it is not a product of letters in random order. Still it is not a gene of the record. The shuffle tests one explanation, "the letters stand in random order", and it says no.

So what would make you believe that an open frame is a gene? More than one kind of evidence:

- a place near the start where the ribosome, the machine that builds proteins, can take hold;
- the habits of the species in its choice of codons, which programs for finding genes learn from known genes [@delcher1999];
- a relative with nearly the same protein, because evolution keeps what is used;
- the cell itself: a method that reads what lies inside the ribosomes found nearly all known genes of the phage, and 55 more pieces that nobody had listed [@liu2013].

The honest name for our 67 is a list of candidates.

::: lab lab:f6-08-lambda-genome (A map of a virus on a strip of paper) {kind=data data=lambda-genome hazard=0 minutes=60 people=none}
*Question.* Can you see from the letters where the genome of phage lambda changes its habits, and which open frames would you bet on?

*Your prediction.* The left half has the share of G and C near 55 percent, the right half near 45. In which half do you expect more stops, and so shorter open frames? The stops are TAA, TAG and TGA.

::: safety
There is no hazard beyond paper, scissors and a screen. Keep the scissors away from small children.
:::

*You need.* The programs `c08windows` and `c08frames`, a strip of paper 50 cm long, a ruler and two pens.

*Steps.*

1. Draw a line of 48.5 cm. One centimetre is 1,000 letters. Mark each 5 cm.
2. Change `size` in `c08windows` to 1,000. Draw the share of G and C as a curve above the line, with 1 mm for each percent above 30.
3. Let `c08frames` print each frame with at least 200 codons: strand, first letter and number of codons. For the other strand, turn the index into a letter of the file. The function `lastLetter` in `c08genes` shows how.
4. Draw the 30 frames as bars, those of the strand of the file above the line and the others below it.
5. Circle the frames that you would bet on. Give a reason for each.
6. Only now open `genes.csv` in the data set `lambda-genes`, and mark the genes with the second pen. How many of your circles are genes?

*What can go wrong.* A frame on the other strand lands in the wrong place. Test the change of numbers with one known case: the gene that runs from letter 37,940 back to letter 37,227 has 237 codons before its stop.

:::

::: check chk:f6-08-expected-by-chance
In a shuffled genome about 10 frames of 100 codons or more turn up on average, and in the phage 67. A classmate says: "So 57 of them are genes." What is wrong with that sentence?
:::

::: check chk:f6-08-more-stops
A bacterium has a genome with 70 percent G and C. Will its stops be more or less common than in a genome with 50 percent? What does this do to long open frames by chance?
:::

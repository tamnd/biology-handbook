---
title: Solutions
---

## Are you ready?

::: answer chk:f6-09-ready
1. `dna[0]` is the first letter, `G`, and `len(dna)` is 7.
2. It takes the next line of the file and answers `true`. At the end of the file it answers `false`.
3. `GATT`, with the indexes 0 to 3.
4. `GTAATC`. The partners of `GATTAC` are `CTAATG`, and read backwards they are `GTAATC`.
5. Two. Each draw brings 0.01 red beans on average, and 200 draws bring 2.
:::

## Check yourself

::: answer chk:f6-09-copies
One molecule would shine too faintly. But the copies can fall out of step, and then one spot shows a mixture of colours.
:::

::: answer chk:f6-09-unequal
Nobody knows at which place the sign is missing. If it is the first, each letter has the doubt of its neighbour, and a guess would hide this.
:::

::: answer chk:f6-09-decode
30, 40 and 20. The chances are 1 in 1,000, 1 in 10,000 and 1 in 100.
:::

::: answer chk:f6-09-two-reads
Both have the average 25. Read C has $3 \times 0.001 + 0.1 = 0.103$ wrong letters to expect. Read D has $4 \times 10^{-2.5} = 4 \times 0.00316 = 0.013$. Read D is eight times better.
:::

::: answer chk:f6-09-index
It asks for a box with the index 154, which does not exist. The program stops with a panic (Chapter 3, Choices and loops).
:::

::: answer chk:f6-09-order
Read Q has a sum of 2.3 before the cut. If you judge first, it is set aside, and its 60 good letters are lost.
:::

::: answer chk:f6-09-one-read-differs
It is most likely a fault of the reading. The sign `+` is the score 10, a wrong letter in ten, and 29 witnesses speak against it.
:::

## Recall

::: answer chk:f6-09-recall
1. The name after `@`, the letters, a line that starts with `+`, and the signs of the scores.
2. The chance is 1 in 1,000.
3. Because a score is a logarithm. Its average hides the one poor letter that brings most of the faults.
4. Copies fall out of step, and the machine reads past the end of short pieces.
5. The letters behind the adapter are not from the virus.
6. All reads of the place show it, with good scores and from both strands.
7. A slice holds values in a row and is asked by an index. A map holds each value under a label of your choice and is asked by this label.
8. Chance chooses which beans get into each sample.
:::

## Problems

::: answer exr:f6-09-four-signs
0.1111 wrong letters. The third letter brings nine tenths of them.
:::

::: solution exr:f6-09-four-signs
The codes 73, 53, 43 and 63 give the scores 40, 20, 10 and 30, with the chances 0.0001, 0.01, 0.1 and 0.001. The sum is 0.1111. The letter with the sign `+` brings 0.1 of this, which is 90 percent.
:::

::: answer exr:f6-09-three-poor-letters
Letters 1, 5 and 8, with the scores 18, 12 and 14, and then `3 poor letters`.
:::

::: solution exr:f6-09-three-poor-letters
Subtract 33 from each code. The eight signs `3>AB-FF/` have the scores 18, 29, 32, 33, 12, 37, 37 and 14. Three are below 20. The program counts the places from 1, because it prints `i+1`:

```text file=examples/F6/c09poor/session.txt region=run
$ go run .
letter 1 has the score 18
letter 5 has the score 12
letter 8 has the score 14
3 poor letters
```
:::

::: answer exr:f6-09-broken-read
Read 2. Its plus line and its signs are missing. The division tells you only if you look at the remainder.
:::

::: solution exr:f6-09-broken-read
1. The name in the message is `@SRR22857920.2`, the second read.
2. Lines 1 to 4 belong to read 1. Lines 5 and 6 are the name and the letters of read 2. Lines 7 and 8, the plus and the signs, are missing.
3. $6 / 4$ is one and a half. In Go the division of two whole numbers gives 1. A program would have to ask whether `lines % 4` is 0.
:::

::: answer exr:f6-09-twice-as-good
0.1 and 10 wrong letters. The new reads are a hundred times better.
:::

::: solution exr:f6-09-twice-as-good
The score 40 is a chance of 0.0001, and 1,000 letters bring 0.1 wrong ones. The score 20 is a chance of 0.01, and they bring 10. A better sentence: "A letter of mine is wrong a hundred times less often than a letter of yours."
:::

::: answer exr:f6-09-forgot-to-subtract
The function takes the code for the score and does not subtract 33.
:::

::: solution exr:f6-09-forgot-to-subtract
1. The line in the loop should start from `float64(code) - 33`.
2. The code of `+` is 43. The function uses $10^{-4.3} \approx 0.00005$. The right chance is $10^{-1} = 0.1$, two thousand times larger.
3. For `III+` the sum by hand is 0.1003, and the function gives far less.
:::

::: answer exr:f6-09-longest-read
More than 21.9 and more than 31.9. Ten times as many letters need ten points more.
:::

::: solution exr:f6-09-longest-read
The expected number is $L \times 10^{-Q/10}$. The rule asks that this is less than 1, so $L < 10^{Q/10}$. Take the base-ten logarithm of both sides: $\log_{10} L < Q/10$, which is $Q > 10 \log_{10} L$. For $L = 154$ the logarithm is 2.19, and the limit is 21.9. For $L = 1540$ it is 3.19, and the limit is 31.9. A read that is ten times as long must have ten times fewer faults for each letter.
:::

::: answer exr:f6-09-letters-that-stay
The whole reads, 118,272 against 103,232. But many of these letters are not from the virus.
:::

::: solution exr:f6-09-letters-that-stay
In the loop, add `len(r.letters)` in place of 1. The program stands in `c09sol1`:

```text file=examples/F6/c09sol1/session.txt region=run
$ go run . lambda-reads.fastq
118272 letters in whole reads
103232 letters when the adapter is cut first
```

$768 \times 154 = 118272$, so the first number is right. Somebody who counts letters would choose the first way, and would carry thousands of letters of adapter and noise into the virus.
:::

::: answer exr:f6-09-somebody-elses-function
It cuts letters off the end while their score is below 20. The calls give `GATTAC` and `GATT`.
:::

::: solution exr:f6-09-somebody-elses-function
`n` starts at 7, the length. `scores[6]` is `/`, whose code is smaller than the code of `5`, so `n` becomes 6. `scores[5]` is `I`, which is not smaller, so the loop ends. The poor sign `+` in the third place stays. In the second call `/`, `-` and `+` fall, and four letters are left:

```text file=examples/F6/c09tail/session.txt region=run
$ go run .
GATTAC
GATT
```

The sign `5` has the code 53, which is the score 20. A good name is `trimPoorEnd`, with the first sentence of this solution as its comment.
:::

::: answer exr:f6-09-few-carry-most
9.3 percent of the letters carry 93 percent of the wrong ones.
:::

::: solution exr:f6-09-few-carry-most
Take the loop of `c09sum`, and add a question for the score, `if score < 20`. The program stands in `c09sol2`:

```text file=examples/F6/c09sol2/session.txt region=run
$ go run . lambda-reads.fastq
14386 letters have a score below 20
they carry 492.7 of 530.8 wrong letters
```

$14386 / 154000 = 0.093$, and $492.7 / 530.8 = 0.93$. To cut poor letters is a good plan where they stand together at an end. Where they are scattered, you know which letters to doubt.
:::

::: answer exr:f6-09-a-human-genome
About 93 million wrong letters, and about 0.03 over each place.
:::

::: solution exr:f6-09-a-human-genome
$3.1 \times 10^9 \times 30 = 9.3 \times 10^{10}$ letters are read. One in 1,000 is wrong, which makes $9.3 \times 10^7$. Over one place lie 30 letters, so $30 \times 0.001 = 0.03$ wrong ones. At most places all 30 agree. At about three in a hundred one differs, against 29 others.
:::

::: answer exr:f6-09-twelve-letters-by-chance
1 in 16.8 million. In 1,000 reads you expect 0.009 hits by chance. Three letters come about 2.4 times in each read.
:::

::: solution exr:f6-09-twelve-letters-by-chance
$4^{12} = 16777216$, so the chance is 1 in 16.8 million at one place. There are $1000 \times 143 = 143000$ places, and $143000 / 16777216 = 0.0085$. For three letters, $4^3 = 64$, and a read has 152 starts, so $152 / 64 = 2.4$ hits. The program would cut most reads at a `CTG` of the virus and throw good DNA away. The price of twelve letters is that an adapter which begins in the last eleven places of a read is not found.
:::

::: answer exr:f6-09-judge-the-average
The step from the average score to a chance. The share is 13.8 percent.
:::

::: solution exr:f6-09-judge-the-average
An average score of 30 does not mean an average chance of 0.001, as read 171 shows: 1.77 and not 0.15. The share is $123 / 891 = 0.138$. A better sentence: "We added the chances of a wrong letter for each read and kept the reads with a sum below 1. That left 768 of 1,000 reads."
:::

::: answer exr:f6-09-back-to-a-score
24.6, ten points below the average of the scores.
:::

::: solution exr:f6-09-back-to-a-score
$530.8 / 154000 = 0.00345$, which lies between 0.01 (score 20) and 0.001 (score 30). The function has one line, `return -10 * math.Log10(chance)`:

```text file=examples/F6/c09sol5/session.txt region=run
$ go run . lambda-reads.fastq
score of the mean chance: 24.6
```

The average of the scores, 35.2, belongs to a chance of 0.0003. On the scale of the logarithm a poor letter lies a few points lower. On the scale of the chances the same letter is a hundred times worse, and this scale answers the question "how many are wrong?"
:::

::: answer exr:f6-09-cut-the-poor-end
954, 954, 955, 955 and 964 reads. Trimming changes little after the adapter is cut.
:::

::: hint exr:f6-09-cut-the-poor-end
Use the loop of your colleague, and shorten both texts. Test a read with no poor letter and a read in which all letters are poor. Compare with this output:

```text file=examples/F6/c09sol3/session.txt region=run
$ go run . lambda-reads.fastq
limit  0: 954 reads, 103232 letters
limit 15: 954 reads, 103208 letters
limit 20: 955 reads, 103255 letters
limit 25: 955 reads, 103247 letters
limit 30: 964 reads, 104313 letters
```

Then ask what stood at the poor ends before the adapter was cut. More letters can stay with a stricter limit, because a trimmed read can pass the rule that it failed before.
:::

::: answer exr:f6-09-promise-and-truth
The scores promise 67 wrong letters, and 187 letters differ.
:::

::: hint exr:f6-09-promise-and-truth
Write `differ(a, b string) int` for two texts of one length, and test it first. Subtract the start of the middle piece from its place in the genome to find where the read begins. Compare with this output:

```text file=examples/F6/c09sol4/session.txt region=run
$ go run . lambda-reads.fastq lambda.fasta
816 reads compared, 96607 letters
wrong letters promised: 67
letters that differ:    187
reads set aside:        19
```

For the third question, print each difference with its place and its score. Some are real changes of the virus, which several reads share. Some stand in the last few letters, where an adapter began too late to be found. Some reads are two pieces of the virus joined together.
:::

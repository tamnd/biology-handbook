---
title: Does the read fit the genome?
---

A rule can be written with care and still be a poor rule. How would you know? For phage lambda you can ask the virus itself: take each read, and look whether it stands in the published genome.

## A test that a machine can do

One wrong letter would spoil the match of a whole read. So we take the 25 letters from its middle. If they stand somewhere in the genome, the read comes from the virus. The search must look at both strands, because a read of the other strand looks like the reverse complement of the file (Chapter 8, Sequences).

By hand, on a small scale: the genome is `AAGATTACACC` and the piece is `TGTAA`. It is not there as it stands. But its reverse complement is `TTACA`, and this one is there, from letter 5 on. So the piece fits, on the other strand.

```go file=examples/F6/c09fit/main.go region=fits
// fits says whether the middle 25 letters of a read stand in the
// genome, on one strand or on the other.
func fits(letters, genome string) bool {
    if len(letters) < 25 {
        return false
    }
    start := (len(letters) - 25) / 2
    piece := letters[start : start+25]
    return strings.Contains(genome, piece) ||
        strings.Contains(genome, reverseComplement(piece))
}
```

The sign `||` means "or". The program asks this question for each of the 1,000 reads, and applies both rules of the last section to it.

```text file=examples/F6/c09fit/session.txt region=run
$ go run . lambda-reads.fastq lambda.fasta
kept    fits    whole reads   adapter cut first
true    true            750                 912
true    false            18                  42
false   true            167                   5
false   false            65                  41
```

## What the rule costs

Look at the third row. The read was set aside, but it fits the virus. That is a good read lost. The rule for whole reads loses 167 of them. The rule that cuts first loses 5. @fig:f6-09-thousand-reads has each read as a dot.

::: figure fig:f6-09-thousand-reads {fig=f6-09-thousand-reads width=1 alt="Two fields of 1,000 dots, left the rule on whole reads, right the rule after the cut. Each field has an upper part, kept, and a lower part, set aside. Filled dots fit the genome, open rings do not. The lower part on the left holds many red dots, good reads that were lost, and the lower part on the right only five."}
The same 1,000 reads under two rules. A filled dot is a read whose middle 25 letters stand in the genome of phage lambda, an open ring is a read whose middle does not. Red dots are good reads that the rule set aside.
:::

So this is the price of being careful. A strict rule leaves good reads, and the harm lies in the other heap. With the reads of a rare plant you would throw away about one good read in five, and you would not know it.

With the cut, 42 reads pass the rule and do not fit. A few may have a wrong letter in the middle 25, and others may come from the bacterium. Our program cannot tell which.

## The letter that is not a mistake

You find a letter in a read that differs from the genome. Is it a fault of the machine, or is the virus in the drop different from the virus in the file?

Take one place, letter 37,742 of the genome. The file has a C there, and before it stand the twelve letters `TGAGAATTTTTG`. The program `c09change` looks for this landmark in all reads and on both strands. It prints the next letter with its score.

```text file=examples/F6/c09change/session.txt region=run
$ go run . lambda-reads.fastq TGAGAATTTTTG
read  31  T  score 38  from the other strand
read  70  T  score 39  from the other strand
read 332  T  score 34  as in the genome file
read 349  T  score 39  from the other strand
read 688  T  score 39  from the other strand
read 714  T  score 39  from the other strand
```

Six reads cross this place, and all six say T. The scores are 34 and more, so a single T would be wrong less than once in 2,000 times. And the six agree, on both strands. Some of them may be copies of one piece, but there are at least three different starts. Faults do not agree like that. The virus in the drop has a T.

This can be checked. The phage lambda that laboratories buy differs from the genome in the archives in a few known letters, and one of them is this one, 37,742, C to T [@carr2020]. It lies in the gene of a protein that keeps the virus asleep inside its bacterium. Above about 37 °C the changed protein fails, and the virus wakes up [@valdezcruz2010]. One letter, and you have read it with your own program.

::: principle prin:f6-09-agreement (Faults scatter, changes agree) {scope="several reads of one place, from separate pieces of DNA of one sample with little variation in it" evidence=lab:f6-09-lambda-reads}
A difference in one read, with a poor score, is most likely a fault of the reading. A difference that all reads share, with good scores and from both strands, is most likely in the DNA. Copies of one piece share its faults, so they count as one witness.
:::

**One line to change.** Run the program with the landmark `AGGTTCTAAGCT` or `CCATTATCGCCT`. The letters behind them are C and G in the genome file. What do the reads say?

::: lab lab:f6-09-lambda-reads (What does a rule for reads cost?) {kind=data data=lambda-reads hazard=0 minutes=60 people=none}
*Question.* How do the limit and the shortest length change what you keep, what you lose, and what slips through?

*Your prediction.* You lower the limit from 2 to 0.5. How many more good reads will you lose? Write a number down.

::: safety
There is no hazard beyond a screen. Look up from it every ten minutes.
:::

*You need.* The program `c09fit`, the file `lambda-reads.fastq`, the file `lambda.fasta` of the data set `lambda-genome`, and squared paper. Each run takes a few seconds, and the thinking takes most of the hour.

*Steps.*

1. Run `c09fit` as it is, and check that you get the table of this section.
2. In the function `good`, change the limit to 0.5, then to 2, then to 5. Write the four numbers of the column "adapter cut first" on paper each time.
3. Put the limit back to 1. Change the shortest length to 50, then to 100, and write the numbers down again.
4. Draw the good reads that you lose against the reads that do not fit and slip through, one dot for each setting. Write the setting beside the dot.

*What to look at.* Which of the two numbers, the limit or the length, moves the dots further? Is there a setting that is best in both directions?

*What can go wrong.* The four numbers of a column must add up to 1,000. If they do not, you have changed more than one line.

*Next.* Move the 25 letters from the middle of the read to its end. Predict first which number grows.
:::

::: check chk:f6-09-one-read-differs
One read in thirty differs from the genome at a place, and the sign under this letter is `+`. What do you conclude?
:::

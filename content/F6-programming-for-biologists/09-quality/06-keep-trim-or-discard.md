---
title: Keep, trim or discard
---

A cook goes through a basket of apples. One goes into the bowl as it is. One has a brown spot, and the cook cuts it out. One is rotten and goes to the hens. You have a basket of 1,000 reads of a virus. You need a rule that says which is which, written down before you look at the result.

## The rule

Our rule has three decisions, each with its reason.

First, cut before you judge. What follows the adapter is no virus, so its doubts should not count against the read. Second, a read must keep at least 25 letters. A short row of letters fits into a genome by chance: there are only 64 different rows of three letters, so any three letters stand all over the virus. Of 25 letters there are $4^{25}$ rows, about a one with fifteen zeros, so a match is no accident. Third, the expected number of wrong letters must be below 1. Then a read has, on average, less than one fault.

::: algorithm alg:f6-09-cut-then-judge (Cut first, then judge)
1. Look for the first letters of the adapter in the read. If they are there, cut the read before them, and cut the signs at the same place.
2. If fewer than 25 letters are left, set the read aside.
3. Turn each sign that is left into a chance, and add the chances.
4. If the sum is below 1, keep the read. If not, set it aside.
5. Write down how many reads each step took, and never delete the file you started with.
:::

## By hand

Three reads, an example with made-up numbers. The second one is like read 171.

| Read | Letters | Adapter starts at | Left after the cut | Sum of the chances that are left | Decision |
| --- | --- | --- | --- | --- | --- |
| P | 154 | none | 154 | 0.4 | keep |
| Q | 154 | letter 61 | 60 | 0.1 | keep the 60 letters |
| R | 154 | letter 11 | 10 | 0.01 | set aside, too short |

Before the cut read Q had a sum of 2.3, because of the poor letters behind the adapter. A rule without step 1 would lose it.

## The program

```go file=examples/F6/c09keep/main.go region=cut
const adapter = "CTGTCTCTTATA"

// cutAdapter gives the part of the read before the adapter.
func cutAdapter(r read) read {
    place := strings.Index(r.letters, adapter)
    if place < 0 {
        return r // this read has no adapter
    }
    r.letters = r.letters[:place]
    r.scores = r.scores[:place]
    return r
}

// good is our rule: at least 25 letters, and fewer wrong letters
// to expect than the limit.
func good(r read, limit float64) bool {
    return len(r.letters) >= 25 && wrongLetters(r.scores) < limit
}
```

`strings.Index` gives the index at which the adapter begins, or -1 when it is not there. The slice `r.letters[:place]` holds all letters before this index. The struct `r` is a copy, so the read in the big slice of the program stays as it was (Chapter 4, Functions).

The two lines that shorten the read belong together. Forget the second one, and the doubts of the adapter are added to a read that no longer has an adapter. No message comes.

Now let the program count the reads that the rule keeps, with and without step 1, for three limits.

```text file=examples/F6/c09keep/session.txt region=run
$ go run . lambda-reads.fastq
limit   whole reads   adapter cut first
  0.5           663                 916
  1.0           768                 954
  2.0           958                 979
```

Read the middle row. If you judge the whole reads, 768 of 1,000 pass. If you cut first, 954 pass. We asked about the letters that matter, and 186 reads came back.

After the cut, the limits 0.5 and 2 differ by only 63 reads. So the choice of the limit matters less than you may fear. Say it in your report all the same.

**One line to change.** In `good`, write 100 in place of 25. Which reads fall now, and does the number for whole reads change?

::: pitfall pit:f6-09-poor-is-not-foreign (A high score does not say whose letter it is)
The letters of the adapter have good scores, often above 35, because the machine reads them well. A rule that looks at scores and at nothing else keeps them. The score answers the question "Did the machine read this letter right?" It does not answer "Is this letter from the virus?"
:::

::: check chk:f6-09-order
Why does the order of the steps matter? Say what happens to a read like Q when you judge first and cut afterwards.
:::

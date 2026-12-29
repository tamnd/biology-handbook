---
title: A program that runs all night
---

You find a torn strip of a newspaper, three words long, and you want to know from which page it comes. You lay it on the first line and move it along, word by word. It is slow, but nobody can say that it is wrong.

A read of DNA is such a strip. Take a short piece of it and call it the word. Then let the word slide along the genome until all its letters fit. A made-up genome of 10 letters and a word of 3 are enough to see the whole work. The genome is `GATTACAGAT`, and the word is `ACA`, as in @fig:f6-13-slide-strip.

::: figure fig:f6-13-slide-strip {fig=f6-13-slide-strip width=1 alt="The letters G A T T A C A G A T in a row with the numbers 0 to 9 above. The word A C A lies below in five rows, each one letter further to the right. Place 0: one letter compared, no fit. Place 1: two letters. Place 2: one. Place 3: one. Place 4: three letters compared, all fit. The sum is 8."}
The word slides to the right. Letters with a frame were compared. At most places the first letter says no at once, so the machine compares 1, 2, 1, 1 and 3 pairs of letters.
:::

Do it with a pencil. At place 0 the machine compares G with A. They differ, so it moves on. At place 1 the A fits and the T does not. Places 2 and 3 fail at the first letter. At place 4 all three letters fit. That makes 8 comparisons for one word.

Here is the function that does this work. It counts its comparisons in the box `steps`, because we want to know how much work it does.

```go file=examples/F6/c13slide/main.go region=find
// findWord slides a word along a genome. It gives the first place
// where all letters fit, counted from 0, or -1 when no place fits.
func findWord(genome, word string) (place, steps int) {
    for place = 0; place+len(word) <= len(genome); place++ {
        i := 0
        for i < len(word) {
            steps++ // one more pair of letters compared
            if genome[place+i] != word[i] {
                break
            }
            i++
        }
        if i == len(word) {
            return place, steps
        }
    }
    return -1, steps
}
```

The outer loop moves the word. The inner loop goes along the word and stops at the first letter that differs. If `i` came to the end of the word, all letters fit, and the function gives the place. If no place fits, it gives -1.

Now the real data: the genome of phage lambda, and 1,000 reads from a run in a public archive. They are the files of Chapter 8, Sequences, and Chapter 9, Quality. From each read we take the letters 21 to 45, a word of 25 letters. A read may come from the other strand. So if the word is not in the genome, the program tries its reverse complement too. It starts a clock before the first read and looks at it after the last one.

```text file=examples/F6/c13slide/session.txt region=run-timed
$ go run . lambda.fasta lambda-reads.fastq
835 of 1000 words found
71619044 pairs of letters compared
time: 559ms
```

First ask whether this can be true. In 835 of 1,000 reads the word is there, letter for letter. The others are not a fault of the program: one wrong letter in the 25 is enough for "not found", and Chapter 9 told how such wrong letters arise. The file with the data gives the same count, 835, made by another program.

Then look at the second line: about 72 million comparisons, for a tiny genome and few reads. And the third: 559 ms, which is about half a second.

All times of this chapter come from one computer on one day in December 2026: a shared server with eight cores, busy with the work of other people, with Go 1.27.5. Our programs were allowed to use two of the cores. Your computer will give other times, and so will ours tomorrow. The counts of steps will be the same.

## What the night is made of

Now take the bacterium *Escherichia coli* with a genome of \num{ecoli-genome} letters [@blattner1997]. This is about 96 times the length of lambda. With a million reads there are also 1,000 times more words. If each step takes as long as before, the time is

$$ 0.559 \times 96 \times 1000 \approx 53{,}700, $$

in seconds. That is about 15 hours. The program is not stuck. It has a night of work to do, and you could know this before you pressed the button.

::: check chk:f6-13-by-hand
Slide the word `GAT` along `GATTACAGAT` by hand. How many comparisons does the function make before it returns, and which place does it give?
:::

A faster computer may save you a part of this night. But let us first look at the steps.

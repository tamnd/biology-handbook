---
title: Doubt along the read
---

A cyclist who rides without hands goes straight at first and wobbles later. Does the machine wobble too? If its faults gather at one end, you can cut that end off and save the rest. So we ask: what is the average doubt at letter 1, at letter 2, and so on up to letter 154?

## By hand

Take three reads of three letters, an example with made-up scores. Write them under each other and work down the columns.

| | letter 1 | letter 2 | letter 3 |
| --- | --- | --- | --- |
| read 1 | 30 | 30 | 20 |
| read 2 | 30 | 30 | 10 |
| read 3 | 20 | 30 | 20 |
| sum of the chances | 0.012 | 0.003 | 0.12 |
| divided by 3 reads | 0.004 | 0.001 | 0.04 |

You need one box for each column. After read 1 the boxes hold 0.001, 0.001 and 0.01, and each new read adds its three chances.

## The program

The row of boxes is a slice. The inner loop runs along one read, and the outer loop takes the next read.

```go file=examples/F6/c09along/main.go region=along
scoreSum := make([]float64, readLength)
chanceSum := make([]float64, readLength)
for _, r := range reads {
    for i, sign := range r.scores {
        score := float64(sign) - 33
        scoreSum[i] += score
        chanceSum[i] += math.Pow(10, -score/10)
    }
}
n := float64(len(reads))
for _, letter := range []int{1, 10, 50, 100, 125, 150, 154} {
    i := letter - 1 // the boxes are counted from 0
    fmt.Printf("letter %3d  score %.1f  chance %.4f\n",
        letter, scoreSum[i]/n, chanceSum[i]/n)
}
```

`make([]float64, readLength)` gives 154 boxes that hold 0. The letters are counted from 1 in our sentences and from 0 in Go, so letter 154 lies in the box with the index 153. The line `i := letter - 1` does this step in one place.

```text file=examples/F6/c09along/session.txt region=run
$ go run . lambda-reads.fastq
letter   1  score 31.5  chance 0.0017
letter  10  score 35.4  chance 0.0006
letter  50  score 37.9  chance 0.0006
letter 100  score 35.1  chance 0.0031
letter 125  score 32.7  chance 0.0074
letter 150  score 29.2  chance 0.0125
letter 154  score 26.6  chance 0.0163
```

The first letter is a little doubtful. At letter 50 the machine is wrong six times in 10,000, and at letter 150 about twenty times as often. So the answer to your second prediction is: at the end.

**One line to change.** Let the last loop run over `[]int{1, 2, 3, 4, 5}`. Is the first letter the only poor one?

## Why the end is poor

One reason you have seen in @fig:f6-09-pictures-in-rounds. Each round leaves a few more copies out of step. After 150 rounds the light of a spot is a choir in which many voices sing the wrong word [@schirmer2015; @pfeiffer2018].

The other reason comes from the bench. Before the reading, the laboratory sticks a short piece of known DNA to both ends of each piece, the adapter. It holds the piece on the glass and gives the machine a place to start. Now suppose that a piece of the virus is only 40 letters long, and the machine reads 154. It reads the 40 letters, runs on into the adapter, and then off its end [@criscuolo2014]. From there on it writes letters for a molecule that is not there.

Look at read 171, whose average score looked so good:

`GGTGAGCCGGTCACCTGGCAGGGGCGACAGTCTGTCTCTTATACACATCTGACGCTGCCGACGATCG` and later `ATCATTAAAAAAAAAAAAAAAAAAAAAGAAAGAAAGGACAAGGA`

The first 31 letters are virus. Then comes `CTGTCTCTTATA`, the first twelve letters of the adapter in this experiment. After the adapter follow many A and then noise.

A program can look for the twelve letters with `strings.Contains`, which answers `true` when one text stands inside another. The program `c09split` splits the reads into two groups and gives the average score of the last letter in each.

```text file=examples/F6/c09split/session.txt region=run
$ go run . lambda-reads.fastq
adapter false  405 reads  last score 32.0
adapter true   595 reads  last score 22.9
```

In 595 of the 1,000 reads the machine ran into the adapter, and these reads have the poor end. @fig:f6-09-along-the-read has the whole story, letter by letter.

::: figure fig:f6-09-along-the-read {fig=f6-09-along-the-read width=1 alt="A graph of the expected wrong letters in 1,000, from 0 to 25, against the letter of the read, from 1 to 154. Three lines stay near 1 until about letter 40. The red line, 595 reads with an adapter, climbs to about 22. The black line, all reads, climbs to about 16. The blue line, 405 reads without an adapter, stays below 5 and jumps to 8 at the last letter."}
How far to doubt each letter, from the scores of the 1,000 reads [@foley2023]. Most of the rise belongs to the reads that ran into the adapter. The reads that stayed inside the virus rise too, but far less. The jump at the last letter is in the data, and we do not know its cause.
:::

One curve had two causes in it, and we saw this only after we split the reads. A second cause that hides in a comparison is called a [[confounder>]], and Volume F20 hunts for them.

::: check chk:f6-09-index
What happens in the program when one read of the file has 200 letters?
:::

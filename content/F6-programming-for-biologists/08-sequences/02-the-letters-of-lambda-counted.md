---
title: The letters of lambda, counted
---

Years before anyone could read the order of the bases, people broke the DNA of phage lambda into pieces and found that the pieces were not alike. Anna Skalka, Elizabeth Burgi and Alfred Hershey wrote in 1968 about how the four bases are spread along the molecule [@skalka1968]. With the letters in a file, you can ask the same on a rainy afternoon.

The number to look at is the share of G and C. In the molecule G and C hold on to each other with more strength than A and T, so a part with much G and C comes apart less easily. Chapter 4, Functions, wrote `gcFraction` for this share. For the whole genome it gives 49.9 percent.

If the first half had only G and C and the second only A and T, the share would still be a half. So we cut the text into windows, pieces of equal length side by side, and count each window by itself.

By hand, take `ATGCGATT` and a window of three letters. The windows are `ATG`, `CGA` and `TT`. They hold 1, 2 and 0 letters G or C, so the shares are 33, 67 and 0 percent. The last window has only two letters, and in a program it causes trouble. A slice such as `dna[6:9]` asks for a letter that is not there, and the program stops.

```go file=examples/F6/c08windows/main.go region=windows
const size = 5000
for start := 0; start < len(dna); start += size {
    end := min(start+size, len(dna))
    share, err := gcFraction(dna[start:end])
    if err != nil {
        log.Fatal(err)
    }
    bar := strings.Repeat("#", int(50*share))
    fmt.Printf("%5d  %5d  %.1f %s\n",
        start+1, end, 100*share, bar)
}
```

The step of the loop is `start += size`, so the finger jumps by 5,000 letters. `min(start+size, len(dna))` takes the smaller of the two numbers, so the last window ends where the text ends. `strings.Repeat("#", n)` writes the sign `#` n times. Here a sign stands for 2 percent.

How many lines will come out, and how long is the last window?

```text file=examples/F6/c08windows/session.txt region=run
$ go run . lambda.fasta
first   last  G+C, percent
    1   5000  56.0 ###########################
 5001  10000  57.0 ############################
10001  15000  58.2 #############################
15001  20000  56.4 ############################
20001  25000  44.8 ######################
25001  30000  39.9 ###################
30001  35000  46.4 #######################
35001  40000  45.5 ######################
40001  45000  48.6 ########################
45001  48502  44.1 ######################
```

There are ten lines, and the last window holds 3,502 letters. The positions are counted from 1, as biologists do, so the program prints `start+1`.

Now read the bars. The first four windows lie between 56 and 58 percent. Then the share falls, and it stays between 39 and 49 percent to the end. The genome has two parts with different habits. @fig:f6-08-base-content shows it with windows of 1,000 letters, and under the curve it shows where the genes of the record lie.

::: figure fig:f6-08-base-content {fig=f6-08-base-content width=1 alt="A line chart above a map of genes. The share of G and C stays between 51 and 61 percent up to letter 22,000, falls to 31 percent near letter 23,500, and then moves between 35 and 53 percent. The boxes on the map are the genes of the two strands, and those up to about letter 19,600 are marked head and tail."}
The share of G and C along the genome of phage lambda, and the 66 genes of its record.
:::

The left part, up to about letter 19,600, holds the genes for the head and the tail. The genes that decide what the virus does inside the cell lie to the right. Why should the two parts differ? Phages swap pieces of DNA when two of them meet in one cell, and the family of lambda looks like a patchwork of pieces with different histories [@casjens2015]. The count fits that story, but it does not prove it.

::: check chk:f6-08-window-size
You change `size` to 50. What gets better, and what gets worse? Think of what F4 says about small samples.
:::

::: check chk:f6-08-two-parts
The first window has 56.0 percent. How many of its letters are G or C?
:::

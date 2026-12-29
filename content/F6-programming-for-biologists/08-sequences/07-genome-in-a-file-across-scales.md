---
title: Genome in a file, across scales
---

Read one letter each second, day and night, without a pause. How long would a genome keep you busy? One letter takes one byte in the file, so the same count gives the size of the file.

| Whose genome | Letters | Size of the file | Read aloud |
| --- | --- | --- | --- |
| phage lambda [@sanger1982] | 48,502 | about 49 kB | 13 and a half hours |
| *Escherichia coli* K-12, its host [@blattner1997] | 4,639,221 | about 4.6 MB | 54 days |
| a human, one set of chromosomes [@nurk2022] | about 3.055 billion | about 3.1 GB | 97 years |

The function `readFasta` reads all three. What changes is the meaning of the answers.

**One bacterium.** The genome of *E. coli* is 96 times as long, so chance has 96 times as many places to try. Its four letters are nearly equally common, as in lambda. So with the same limit we expect about $96 \times 9.55 \approx 920$ frames of chance. The people who read this genome listed 4,288 genes for proteins in it [@blattner1997]. A longer genome needs a stricter limit, or other evidence.

**One animal.** In 1977 Louise Chow and co-workers looked at messages that a virus makes in human cells. The beginning of each message came from three places that lie far apart on the DNA [@chow1977]. Our own genes are written in this way too. A human gene has on average about nine pieces, and most pieces are shorter than 200 letters [@sakharkar2004]. The cell copies the whole stretch and joins the pieces.

So what would `openFrames` find in a human gene? A piece of 200 letters has at most 66 codons, and our limit was 100. The program would run without an error and pass over most of our genes. Before you use a program on another living thing, ask what it takes for granted.

::: check chk:f6-08-scale-of-chance
You want at most one frame of chance in the whole genome of *E. coli*. Each codon more in the limit multiplies the number by about $61/64$. Will 200 codons do, or do you need about 250?
:::

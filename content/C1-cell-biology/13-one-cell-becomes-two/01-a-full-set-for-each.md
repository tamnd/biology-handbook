---
title: A full set for each
---

Think of what a cell must hand on. A human cell keeps its instructions in DNA, a long double helix read in units called base pairs. One set of human chromosomes holds \qty{3.055e9}{} base pairs [@nurk2022]. A body cell holds two sets, one from each parent, so about \qty{6.1e9}{} base pairs, and this is cut into 46 pieces. Each piece, wound tight around proteins, is a chromosome. Count them in a human body cell and you find 46: this is 23 pairs, one of each pair from the mother and one from the father. The count was settled in 1956, when Joe Hin Tjio and Albert Levan counted 46 in cells grown from human tissue, and ended the belief, held for thirty years, that the number was 48 [@tjio1956].

Now the problem of division comes into view. If a cell simply split in two, each half would get about 23 chromosomes, and neither half could live. A cell cannot share out its chromosomes the way you share a bag of marbles. It must first make a second full set, so that there are two, and then give one whole set to each new cell. @fig:copy-and-split shows the two steps: copy, then split.

::: figure fig:copy-and-split {fig=c1-13-copy-and-split width=0.85 alt="Top row: one cell with four chromosomes of different lengths and colours, a simple stand-in for a full set. An arrow labelled copy leads to the same cell with each chromosome now doubled, the two copies joined at a narrow waist. A second arrow labelled split leads to two cells, each with the original four chromosomes. Below, a wrong path shows a cell splitting without copying first, giving two cells each with only two chromosomes, marked with a cross."}
The right way, above: copy every chromosome, then give one copy of each to each new cell. The wrong way, below: splitting without copying first leaves each cell short. A cell with the wrong number of chromosomes usually dies.
:::

## Sister chromatids

When a cell copies a chromosome, the two copies do not drift apart. They stay stuck together along their length, held most tightly at a pinched region called the centromere. The two joined copies are **sister chromatids**: two identical DNA helices, made in the copying, held together until the moment they are pulled apart. While they are joined, the pair still counts as one chromosome, because a chromosome is counted by its centromeres. This is why the answer to the first prediction matters.

::: example ex:count-after-copying (Counting chromosomes before and after copying)
A human cell in its resting state has 46 chromosomes, each a single DNA helix. It then copies all its DNA. Now each chromosome is two sister chromatids joined at one centromere. How many chromosomes are there, and how much DNA?

There are still 46 chromosomes, because there are still 46 centromeres. But there are 92 chromatids, and the amount of DNA has doubled, from about \qty{6.1e9}{} to about \qty{12.2e9}{} base pairs per cell. When the cell divides, the sisters are pulled apart, and each new cell gets 46 chromatids, which become its 46 chromosomes. The answer to the first prediction is therefore 46 chromosomes and twice the DNA.
:::

The centromere does two jobs. It holds the sisters together, and it is the place where the pulling machine will later grip. You meet the gripping part, the [[kinetochore>]], in @sec:the-spindle. For now, hold on to one picture: a copied chromosome looks like the letter X, two sisters crossing at the centromere, and the whole of this chapter is about making those X shapes and then splitting each one down the middle. @fig:human-karyotype shows a full human set laid out this way.

::: figure fig:human-karyotype {fig=c1-13-human-karyotype width=0.9 alt="Forty-six human chromosomes laid out as 23 numbered pairs, from the long pair 1 to the short pairs 21 and 22, then the sex pair X and Y. Each chromosome is drawn as two sister chromatids joined at a waist, with light and dark bands across its length."}
The 46 chromosomes of one human cell, copied and sorted into 23 pairs, in the usual order of their numbers, which is nearly the order of length. Each is drawn as two sister chromatids joined at the centromere. The bands are a stain pattern that tells one chromosome from another. This layout is called a karyotype.
:::

So the task of division has a clear shape. Copy about \qty{6.1e9}{} base pairs without a mistake, keep each pair of sisters together until the right moment, then pull every pair apart at once and send one sister to each end. The rest of the chapter is the machinery and the timing that get this done. We start with the timing.

::: check chk:count-tetraploid
Some liver cells have 92 chromosomes instead of 46. Before such a cell divides, it copies its DNA. How many chromatids does it then hold? How many chromosomes go to each new cell?
:::

::: check chk:why-not-share
Why can a cell not simply divide its 46 chromosomes into two groups of 23, the way you would deal cards? Say what each new cell would be missing.
:::

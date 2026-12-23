---
title: Eight classes and the order
---

Here are the counts. Out of 1000 offspring of the [[three-point-cross]], the eight phenotypic classes came out as in the table. Each class is named by the mutant traits it shows, so $a\,c$ means an offspring that is mutant for $a$ and $c$ but wild-type for $b$. The table is drawn as a bar chart in @fig:g1-09-eight-classes.

| Class (mutant traits) | Count |
| --- | --- |
| $+\,+\,+$ | 359 |
| $a\,b\,c$ | 353 |
| $a\,c$ | 95 |
| $b$ | 93 |
| $a$ | 46 |
| $b\,c$ | 42 |
| $a\,b$ | 6 |
| $c$ | 6 |

::: figure fig:g1-09-eight-classes {fig=g1-09-eight-classes width=1 alt="A bar chart of the eight phenotypic classes of a three-point test cross, from a worked total of one thousand offspring. The horizontal axis lists the eight classes by the mutant traits they carry. Two tall bars on the left, plus plus plus at 359 and a b c at 353, are labelled parental. Then a c at 95 and b at 93, then a at 46 and b c at 42, each pair shorter than the last. Two tiny bars on the right, a b at 6 and c at 6, are labelled double crossover. A note reads parental most common, double crossover rarest."}
The eight classes, tallest first. They come in four pairs, because every gamete has a partner that is its mirror at all three genes. The two tallest are the parental classes, the two chromosomes the trihybrid started with. The two shortest, $a\,b$ and $c$, come from a crossover in both intervals at once.
:::

Read the table from the two ends. The two largest classes, $+\,+\,+$ at 359 and $a\,b\,c$ at 353, are the parental classes: they carry the same combinations of alleles the trihybrid parent carried, all three mutant together or all three wild together. They are the most common because most gametes have no crossover in this short stretch of chromosome. The two smallest classes, $a\,b$ at 6 and $c$ at 6, are the rarest. A class this rare needs two crossovers in the same meiosis, one in each interval.

::: definition def:double-crossover (Double crossover)
A **double crossover** is a gamete made with a crossover in both intervals between three genes in the same meiosis. Because it needs two crossovers at once, and each is already uncommon, the double-crossover classes are the two rarest of the eight. Their rarity is what makes them useful: they are easy to pick out, and they point straight at the middle gene.
:::

Now find the order, and you need no arithmetic for it. The rule is in @fig:g1-09-gene-order. Compare a double-crossover class with a parental class. A crossover in both intervals swaps the middle gene over, while leaving the two outer genes where they were. So the double-crossover class differs from the parental class at the middle gene only. Line them up: the parental class is $a\,b\,c$, all three mutant; the double-crossover class is $a\,b$, mutant for $a$ and $b$ but wild for $c$. The one gene that has flipped is $c$. Therefore $c$ is the middle gene, and the order is $a$, $c$, $b$.

::: figure fig:g1-09-gene-order {fig=g1-09-gene-order width=0.95 alt="Two chromosomes drawn one above the other, with three gene positions aligned in columns headed a, b and c. The upper chromosome is the parental class: all three dots are filled. The lower chromosome is a double-crossover class: the a and b dots are filled but the c dot is open. A dashed ring round the c column marks the one gene that differs between the two, with the note only the middle gene differs. An arrow points down to a single line carrying a, then c, then b, labelled true order a c b."}
The middle gene, found by eye. The parental chromosome is mutant at all three genes. The double-crossover chromosome is mutant at $a$ and $b$ but wild at $c$: only the middle gene has moved. Whichever gene differs between a parental class and a double-crossover class is the one in the middle.
:::

The rule works because of how crossovers act. A single crossover in one interval separates the gene on one side of it from the two on the other side. A crossover in both intervals, though, reaches in and lifts out only the piece between them, which carries the middle gene, and puts it back the other way round. The outer two genes stay with their original partners. So the middle gene, and only the middle gene, is the one that a double crossover moves away from its parental neighbours.

::: check chk:g1-09-find-middle
In a three-point cross the parental classes are $d\,e\,f$ and $+\,+\,+$, and the two rarest classes are $d\,f$ and $e$. Which gene lies in the middle, and how do you know? Write the order of the three genes.
:::

::: check chk:g1-09-why-rarest
Why are the double-crossover classes always the two rarest of the eight? What would it mean if a class you thought was a double crossover turned out to be as common as a single-crossover class?
:::

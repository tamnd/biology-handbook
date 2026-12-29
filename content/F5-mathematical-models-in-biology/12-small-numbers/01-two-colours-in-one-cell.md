---
title: Two colours in one cell
---

Michael Elowitz, Arnold Levine, Eric Siggia and Peter Swain asked in 2002 why sister cells with the same DNA are not alike [@elowitz2002]. They worked with *Escherichia coli* and put two genes into its DNA. One codes for a protein that glows cyan, a blue-green, and the other for a protein that glows yellow.

## The same switch twice

A gene has a stretch of DNA in front of it where the cell starts to read. It is called the promoter, and it works as the switch of the gene. When the gene is read, the cell makes a message, a thread of messenger RNA. Ribosomes read the message and make protein from it. After a few minutes the message is broken up. All this is [[gene-expression>]].

The two genes of the experiment had identical promoters. They also sat equally far from the point where the copying of the DNA starts, so a cell holds as many of one as of the other [@elowitz2002].

Now compare two explanations for unequal sisters.

- *Something of the whole cell differs.* One cell is larger, or it has more ribosomes. This changes both colours in the same direction.
- *The steps at each gene are a matter of luck.* The next message comes from one gene now and from the other later. This changes each colour by itself.

One colour cannot tell the two apart. Two colours can.

## Read the picture

In panel a of @fig:f5-12-two-colours the dots lie along the line on which both colours are equal. The cells differ, but in each cell the two genes agree. In panel b the dots fill a round cloud, and one colour of a cell does not help you to guess the other. In panel c both causes are at work.

::: figure fig:f5-12-two-colours {fig=f5-12-two-colours width=1 alt="Three graphs of yellow light against cyan light, both from 0 to 2 times the mean, with a thin line of equal light. Panel a, the whole cell differs: the dots lie close to the line. Panel b, each gene has its own luck: a round cloud around the point 1, 1. Panel c, both: a long cloud along the line with some width across it."}
Two colours separate two causes. Each dot is one cell of a simulation with made-up numbers. (a) Only the whole cell differs. (b) Each gene has its own luck. (c) Both. The width across the line shows the luck of the single genes.
:::

## What the cells showed

The authors gave the spread of the light as the standard deviation divided by the mean. This is the coefficient of variation of Volume F4, and in this field people call it *noise*. If the typical cell is 20 percent off the mean, the noise is 0.20.

::: evidence ev:f5-12-two-colours (Do two genes with one switch agree in one cell?)
*Question.* Do cells with the same DNA differ because the whole cell differs, or because the steps at each gene are a matter of luck?

*Method.* Strains of *E. coli* carried one gene for cyan light and one for yellow light, with identical promoters. The spread of the light was split into the part that both genes share and the part that each has by itself [@elowitz2002].

*Control.* The two genes are the control for each other, because they sit in the same cell at the same time. In some strains a repressor protein held the promoters nearly shut. A substance that takes the repressor off the DNA was then given to the same strain.

*Result.* The own part was never zero. It was 0.055 with the promoters open and 0.19 to 0.25 with the repressor at work, as the table below shows.

*Rules out.* It rules out that sisters differ only through the state of the whole cell. That would leave the two colours of a cell equal, up to the error of the measurement.

*Open.* The numbers do not tell which step brings the luck, a message or a protein.
:::

| Strain | State of the genes | Protein, as a share of M22 | Own part | Shared part | Total |
| --- | --- | --- | --- | --- | --- |
| M22 | open, no repressor | 1 | 0.055 | 0.054 | 0.077 |
| MG22 | held nearly shut | 0.057 | 0.19 | 0.32 | 0.37 |
| RP22 | held nearly shut | 0.030 | 0.25 | 0.33 | 0.41 |
| RP22 | repressor taken off | 1.00 | 0.063 | 0.098 | 0.117 |

From the first row to the second the cells made less protein, and the spread grew by a factor of about five. Small numbers are noisy numbers, and for the reason we need a model.

## The parts add as squares

In the second row the two parts would make 0.51 as a sum, and the table says 0.37. For two independent causes of spread the squares add.

::: example ex:f5-12-squares (The total noise of strain MG22)
The own part is 0.19 and the shared part is 0.32. The total is $\sqrt{0.19^2 + 0.32^2} = \sqrt{0.0361 + 0.1024} = 0.37$, the number of the table. In the squares, the own part makes $0.0361/0.1385 = 0.26$ of the total, so about a quarter.
:::

The reason is that the [[variance>]] of a sum of two independent quantities is the sum of their variances, and a variance is the square of a standard deviation. Volume P1 of Math 3.0 has the proof. That the two causes are independent is an assumption.

::: check chk:f5-12-one-colour
A friend repeats the experiment with the cyan gene only, and finds a noise of 0.37. What can the friend not find out?
:::

::: check chk:f5-12-equal-cells
In a strain the cells differ much from each other, but each cell has the same light in both colours. Where would its dots lie in @fig:f5-12-two-colours? Which part of the noise is near zero?
:::

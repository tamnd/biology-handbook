---
title: One gene, several messages
---

In your neck, in the thyroid gland, some cells make a hormone of 32 amino acids, calcitonin. In your nerves, some cells make a messenger of 37 amino acids that widens blood vessels. It is called CGRP. The two have different sequences, different places and different jobs. They come from the same gene.

## A gene with two endings

In the early 1980s the group of Michael Rosenfeld and Ronald Evans studied the message for calcitonin in rats. In other tissue they met a message from the same gene that was not the same. It began alike and ended otherwise.

::: evidence ev:g2-06-calca (Two genes, or one gene spliced in two ways?)
*Question.* Two messages begin with the same sequence and end with different ones. Do they come from two genes that are alike at the front, or from one gene?

*Predictions.* If there are two genes, the common front stands twice in the DNA. If there is one, the front stands once, and both endings lie behind it.

*Method.* Susan Amara and co-workers compared the two messages with the cloned gene, and looked for each message in the thyroid gland and in the brain [@amara1982].

*Control.* Each tissue was tested for both messages in the same way.

*Result.* One stretch of DNA held the common front and, behind it, first the end for calcitonin and then the end for the other. The message for calcitonin was the main one in the thyroid, and the other in a part of the brain, the hypothalamus. A year later the group found the new peptide itself in nerve cells [@rosenfeld1983]. They knew its sequence from the message before anybody had seen it.

*Rules out.* A gene for each protein.

*Open.* How a nerve cell and a thyroid cell come to treat the same precursor in different ways.
:::

::: definition def:g2-06-alternative (Alternative splicing) {lean="none: a term of biology"}
**Alternative splicing** is the splicing of the same kind of precursor RNA in more than one way, so that one gene gives messages with different exons.
:::

The human gene is called *CALCA*. @fig:g2-06-two-messages shows it to scale from the record.

::: figure fig:g2-06-two-messages {fig=g2-06-two-messages width=1 alt="Three rows. In the middle the gene CALCA to scale, 5,736 bases long, with six numbered boxes on a thin line; boxes 1, 2 and 3 are orange, box 4 is blue, boxes 5 and 6 are plum. Bent lines above the gene join 1 to 2, 2 to 3 and 3 to 4, and lead to the message 1 2 3 4 of the thyroid gland. Bent lines below it join 1 to 2, 2 to 3, 3 to 5 and 5 to 6, and lead to the message 1 2 3 5 6 of nerve cells."}
The human gene *CALCA* and two of its messages. Above: in cells of the thyroid gland, exon 3 is joined to exon 4, and the tail is added behind it. Below: in nerve cells, exon 3 is joined to exon 5. The messages are drawn at 2.4 times the scale of the gene. In the record, exon 1 of the two messages has slightly different ends.
:::

::: example ex:g2-06-two-proteins (How long are the two proteins?)
Exons 1, 2 and 3 are common. Exon 1 has no coding bases, exon 2 has 86 and exon 3 has 141. *Work out the lengths of both proteins.*

- Calcitonin message: exon 4 adds 199 coding bases. $86 + 141 + 199 = 426 = 142 \times 3$, so 141 amino acids and a stop.
- CGRP message: exon 5 adds 160, and exon 6 adds none. $86 + 141 + 160 = 387 = 129 \times 3$, so 128 amino acids and a stop.

*What is shared?* $86 + 141 = 227 = 75 \times 3 + 2$. The first 75 amino acids are the same, and codon 76 is shared between two exons. Then enzymes cut calcitonin, the residues 85 to 116, out of the one chain, and CGRP, the residues 83 to 119, out of the other. These two pieces share nothing.
:::

## Ways to choose

A cell can use a border or pass over it. From this come a few patterns.

- One exon is in or out.
- Out of a row of exons one is taken, never two.
- An exon is a little longer or shorter, because it has two borders to choose from.
- An intron stays in, often with a stop codon.
- The message ends with another last exon, which has its own tail signal.

*CALCA* shows the last pattern. The two endings compete. If the signal of exon 4 is used, the message ends there. If the machine passes over it, exon 5 is joined.

The choice is made by proteins that bind the precursor. Some sit on an exon and help the spliceosome to find a weak border next to it. Others cover a border or the branch. Cells of different kinds have different sets of these proteins, so they read the same precursor differently. To predict from a sequence what a given cell will do is still hard.

## How much of it is there?

Count the messages in human tissues, and about 95 percent of the genes with several exons give more than one [@pan2008]. Another group found 92 to 94 percent in the same year [@wang2008iso]. Take care with these figures. They count RNA. A message that is found once in a thousand may be a slip of the machine, and for many forms nobody has yet found the protein.

A gene of flies has gone far beyond two. Dscam1 of *Drosophila* has 95 exons that can vary, in four groups, and each message takes one from each group [@schmucker2000].

::: example ex:g2-06-dscam (Count the messages of one gene)
The four groups have 12, 48, 33 and 2 exons to choose from [@yue2016]. If each choice is free, there are $12 \times 48 \times 33 \times 2 = 38016$ messages.

*Compare.* The whole fly has about 14,000 genes. *Be careful.* It is the number of *possible* messages. One cell makes a few of them. And exons are only left out or chosen: they stay in the order of the gene.
:::

::: check chk:g2-06-three-cassettes
A gene has eight exons. Exons 3, 5 and 6 can each be in or out, and the choices are free. How many different messages can there be?
:::

::: check chk:g2-06-loss-exon-four
A person inherits a *CALCA* copy without the 3' splice site in front of exon 4. Which of the two messages do you expect from this copy in the thyroid gland?
:::

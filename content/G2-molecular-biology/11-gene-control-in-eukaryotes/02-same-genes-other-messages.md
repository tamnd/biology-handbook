---
title: The same genes, other messages
---

Take a drop of human blood and a sliver of human liver. Break the cells, throw away the DNA and the proteins, and keep the RNA. Now draw one million messages from each tube at random and write down from which gene each one came.

Both kinds of cells have the same DNA. The two lists look as if they came from two different animals. In blood, about 267,000 of the million messages come from one gene, *HBB*, the gene of the beta chain of [[haemoglobin>]]. In liver the same gene gives 367. The gene *ALB*, for the main protein of blood plasma, gives 25,201 messages in liver and two or three in blood [@gtex2020].

Such counts are called *transcripts per million*, TPM. A project named GTEx made them for dozens of tissues, from 838 people who had died and whose families agreed. @fig:g2-11-tissue-messages shows eight genes in seven tissues. The figure gives the middle value of all donors.

::: figure fig:g2-11-tissue-messages {fig=g2-11-tissue-messages width=1 alt="A table of circles with eight genes as rows and seven tissues as columns. HBB has its largest circle in blood, ALB in liver, PRSS1 in pancreas, PGC in stomach, CKM in muscle, KRT1 in skin and TG in thyroid. These circles lie on a diagonal and are orange. The other circles of these rows are smaller and pale. The last row, ACTB, has a large blue circle in each tissue."}
Messages of eight genes in seven human tissues. Orange marks the tissue with the most messages of a gene. The area of a circle grows with the logarithm of the count, so a small circle can stand for a thousandth of a large one [@gtex2020].
:::

Read one row at a time. The enzyme gene *PRSS1* belongs to the pancreas, *CKM* to muscle, *KRT1*, a gene for keratin, to skin. But the last row is different. *ACTB* makes actin for the skeleton of the cell, and each tissue reads it. Biologists call such genes *housekeeping genes*. A cell type is a long common list and a short list of its own.

::: lab lab:g2-11-which-tissue (Which tissue is it?) {kind=data data=tissue-messages hazard=0 minutes=40}
*Question.* Can you name a tissue from its messages?

*Your prediction.* Which three genes of the table would you ask for first? Why does *RPLP0*, a gene for a protein of the ribosome, not help you?

*Work.* Three samples have lost their labels. The numbers are transcripts per million.

| Gene | What its protein does | Sample X | Sample Y | Sample Z |
| --- | --- | --- | --- | --- |
| *PGC* | cuts protein in the stomach | 0.4 | 11.5 | 2.2 |
| *PRSS1* | cuts protein in the gut | 1.1 | 78,677 | 7.0 |
| *INS* | insulin | 0.1 | 2,325 | 0.3 |
| *KRT1* | keratin | 14,326 | 1.2 | 1.1 |
| *ALB* | albumin of the plasma | 0.8 | 323 | 25,201 |
| *HBB* | beta chain of haemoglobin | 40.8 | 16.5 | 367 |
| *RPLP0* | part of the ribosome | 2,571 | 1,421 | 535 |

1. Name the three tissues.
2. Sample Y has two genes with high counts, for two jobs that different cells do. What does this say about a "tissue"?
3. *HBB* has a count in each sample. In whole blood it is 267,405. Suppose that all *HBB* messages in Z come from blood in the vessels. Which share of the messages of Z came from blood?
4. Open the full table in the data folder. It has nine tissues and 15 genes. Find a gene that is high in the cortex of the kidney and nearly zero elsewhere.

*What could be wrong.* A share is not an amount. If one gene fills a quarter of all messages, each other gene gets a smaller share, even when its number in the cell stays the same. The donors had died hours before, and some messages decay fast.
:::

::: check chk:g2-11-lab-tissues
Finish @lab:g2-11-which-tissue on paper first. Then compare your four answers with those in the solutions.
:::

So a piece of liver holds haemoglobin messages, and no liver cell needs to make them. The blood brought them. A tissue is a mixture. Newer methods count the messages of one cell at a time, and Volume G12 is about them.

## Made in one tissue, or destroyed in all others?

A list of messages does not say how the difference arose. Think of two rival ideas. In the first, all cells copy all genes into RNA, and most cells destroy what they do not need. In the second, the copying itself differs. The bacteria of Chapter 10 save the cost at the first step. Do we?

::: evidence ev:g2-11-made-in-the-nucleus (Liver messages are made in liver nuclei)
*Question.* Is the gene for a liver protein copied in the nuclei of other tissues too?

*Method.* Eva Derman, James Darnell and co-workers took nuclei out of cells of liver and of brain. RNA chains that had been started went on growing for a short time in the tube, and they took up radioactive letters. The new RNA was then held against DNA copies of messages that are found only or mainly in liver [@derman1981].

*Control.* The same work was done with the nuclei of each tissue, so a sequence that glows with one and not with the other shows a difference in copying.

*Result.* New RNA of these genes came from the nuclei of the liver only.

*Rules out.* For these genes, that brain cells make the message and then destroy it.

*Open.* The test covered a few messages. Other genes are controlled later, on the way from RNA to protein.
:::

So for many genes the main switch is where it is in bacteria, at [[transcription>]]. It is not the only place. A cell can cut a message in more than one way (Chapter 6, RNA processing) and let it live long or not (Chapter 12, Small RNAs). It can read it often or seldom (Chapter 8, Translation), and it can destroy the protein. Each step can turn the amount up or down.

## Where the DNA is not the same

"All cells have the same DNA" is a good rule with known exceptions. B cells and T cells cut and join a few of their genes, as you saw. A ripe red blood cell of a mammal has no nucleus at all. An egg or a sperm has one set and not two. And each cell has some mutations of its own, since copying makes errors. None of this explains why a liver cell reads *ALB* and a skin cell reads *KRT1*. The reason must lie in what sits on the DNA.

::: check chk:g2-11-reads-three-genes
A sample from a museum has high counts for *CKM* and for *HBB*, and near zero for *ALB*. Name the tissue. What is the simplest explanation for *HBB*?
:::

::: check chk:g2-11-two-ideas
In a second experiment you find new RNA of gene Q in the nuclei of liver and of brain, but the finished message only in liver. What do you conclude about gene Q?
:::

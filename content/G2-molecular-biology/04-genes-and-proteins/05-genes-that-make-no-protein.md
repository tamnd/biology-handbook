---
title: Genes that make no protein
---

In the nucleus of a cell from the salivary gland of a fly there is a dark round body. It hangs at one place of one chromosome, always the same place. It is the nucleolus, and biologists call the place its organiser. You can breed flies that have one, two, three or four of these places in each cell. In 1965 these flies helped to answer the question what a gene can be.

## An RNA that is not a message

Most of the RNA in a cell is not a message. It is part of the ribosomes, the machines that make protein. This [[ribosomal-rna>|ribosomal RNA]] never becomes a protein. It works as it is.

So where does it come from? If the cell copies it from DNA, there must be stretches of DNA with the matching letters. They would be genes in the full sense: they pass from parents to children, they can mutate, they lie at a place on a chromosome, and the cell makes something useful from them. Only the useful thing is not a protein.

Ferruccio Ritossa and Sol Spiegelman had a tool for finding such stretches. An RNA pairs with DNA that has the matching letters. Fix the DNA of a fly on a filter, pour radioactive ribosomal RNA over it, and wash. What is left on the filter tells how much matching DNA there is.

::: evidence ev:g2-04-rrna-dose (Where are the genes for ribosomal RNA?)
*Question.* Do the stretches of DNA that match ribosomal RNA lie at the organiser of the nucleolus, or are they spread over the chromosomes?

*Predictions.* If they are spread, one more or one fewer organiser changes almost nothing. If they all lie at the organiser, the amount of bound RNA must go up in equal steps: one dose binds half as much as two doses, and four doses bind twice as much.

*Method.* The authors fixed DNA from four stocks of *Drosophila melanogaster* on filters. The cells of these stocks have one to four organisers. They added more and more radioactive ribosomal RNA of the fly, until no more stayed [@ritossa1965].

*Control.* Ribosomal RNA of *E. coli* with another radioactive label was in the same tube. It should not fit, and hardly any of it stayed. An enzyme removed all RNA that was not paired. Males and females with two doses gave the same value.

*Result.* The usual flies, with two doses, bound RNA equal to 0.27 percent of their DNA. With one, three and four doses the amount came close to half, one and a half, and two times this value (@fig:g2-04-rrna-dose).

*Rules out.* Genes for ribosomal RNA that are spread over all chromosomes, to within the error of a few hundredths of a percent.

*Open.* How the copies lie at the organiser, and how many of them work.
:::

::: figure fig:g2-04-rrna-dose {fig=g2-04-rrna-dose width=1 alt="A graph. Across: ribosomal RNA added, 0 to 4.2 micrograms. Upwards: RNA bound, 0 to 0.54 percent of the DNA. Four groups of points rise and level off, for one, two, three and four doses. Dashed lines at 0.135, 0.270, 0.405 and 0.540 percent mark the levels that are expected in equal steps. The points for two, three and four doses end near their lines, and those for one dose end a little above theirs."}
Ribosomal RNA bound by the DNA of flies with one to four organisers. The points are read from the graph of the paper. The dashed lines are the prediction: the level for two doses is taken as right, and the others follow from it in equal steps.
:::

::: example ex:g2-04-share-per-dose (Is each dose worth the same?)
*Read the graph.* Take the points with at least 2.8 micrograms of RNA, where the curves are nearly flat. Their means are 0.153, 0.272, 0.409 and 0.524 percent for one, two, three and four doses. *Divide by the dose.*

| Dose | Mean level (%) | Level for one dose (%) |
| --- | --- | --- |
| 1 | 0.153 | 0.153 |
| 2 | 0.272 | 0.136 |
| 3 | 0.409 | 0.136 |
| 4 | 0.524 | 0.131 |

*Compare.* If each dose is worth the same, the last column is constant. It is, within about 10 percent, and the first value stands out a little. If the genes were spread evenly over all chromosomes, the *middle* column would be constant. The data are far from that: it grows by a factor of 3.4.
:::

From their numbers the authors worked out that a fly has at least a hundred copies of this gene in each set of chromosomes, one after the other.

## Why so many copies?

For a gene for a protein one copy is often enough. Ribosomes read its message many times, and each reading gives a new chain. So one gene can fill a cell with protein in two steps of multiplication. A gene for ribosomal RNA has only the first step. The RNA *is* the product, and each new ribosome needs its own copy.

::: example ex:g2-04-two-multiplications (One step or two)
Take round numbers for a cell that has a day for the work. One gene gives an RNA once every 3 seconds, and ribosomes translate each message 1,000 times before it falls apart. *How many end products can one gene give in a day?*

A day has 86,400 seconds, so there are $86400/3 = 28800$ RNAs. For a gene of a structural RNA this is the end: 28,800 molecules. For a gene of a protein it goes on: $28800 \times 1000 = 28800000$ chains, almost 29 million.

*What follows?* If the cell needs 5 million ribosomes for each new daughter cell, it needs $5000000/28800 = 174$ genes at work, or about 170. The same demand for a protein is met by one gene. The numbers are made up, but the factor of 1,000 between the two cases is why genes for ribosomal RNA come in rows of copies.
:::

## Small ones, and the first one that was read

[[transfer-rna>|Transfer RNA]] is another RNA that works as it is. It brings the amino acids to the ribosome. In 1965 Robert Holley and his co-workers published the whole sequence of one of them, the one for alanine from yeast [@holley1965]. It was the first nucleic acid whose sequence was known from end to end. So the first gene product of this kind to be read was small, about 80 letters long, and it made no protein.

::: definition def:g2-04-rna-gene (RNA gene) {lean="none: a term of biology"}
An **RNA gene** is a gene whose working product is an RNA that is not translated into protein.
:::

You will meet more of them. In Chapter 6 small RNAs help to cut and join messages. In Chapter 8 the ribosome joins amino acids with a centre made of RNA. In Chapter 12 RNAs of about 22 letters turn other genes down.

## How many are there?

The project GENCODE keeps a catalogue of all human genes that have been found. Release 50 lists 78,733 of them [@gencode50; @gencode2025]:

| Kind | Number |
| --- | --- |
| genes for proteins | 19,442 |
| genes for long RNA with no protein | 35,885 |
| genes for small RNA | 7,608 |
| pseudogenes, broken copies of other genes | 14,702 |
| other kinds | 1,096 |

So only about a quarter of the entries are genes for proteins, $19442/78733 = 24.7$ percent.

Read this table with care. An entry says that an RNA is made from this place, or that the sequence looks like a known gene. It does not say that the RNA *does* something. For a few thousand small ones the work is known. For most of the long ones it is not known, and some may do nothing.

So when you hear "humans have about 20,000 genes", the sentence means genes for proteins. It leaves out the genes that make up most of the RNA in every one of your cells.

::: check chk:g2-04-spread-genes
Suppose that the genes for transfer RNA lie at many places on all chromosomes. What would the experiment of Ritossa and Spiegelman show with transfer RNA in the place of ribosomal RNA?
:::

::: check chk:g2-04-frame-in-rna-gene
One letter is lost in the middle of a gene for transfer RNA. A friend says: "Now the reading frame is shifted, and all amino acids after it are wrong." What is wrong with this sentence? Can the loss still do harm?
:::

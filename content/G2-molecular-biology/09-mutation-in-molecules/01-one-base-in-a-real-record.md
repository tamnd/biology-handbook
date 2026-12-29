---
title: One base in a real record
---

Open the record of the human beta-globin gene in a database. It is a page of letters. Here are places 51 to 95, written as the coding strand from 5' to 3', in groups of three:

```text
place 51   ATG GTG CAT CTG ACT CCT GAG GAG AAG TCT GCC GTT ACT GCC CTG   place 95
```

Place 1 is the first base of the message. The first ATG begins at place 51, and there the ribosome starts. Now count to place 70. It is the A in the first GAG. In a copy of the gene for haemoglobin S this letter is a T, and the codon is GTG. The other 1,607 letters can be the same. In this chapter codons are written as they stand in the gene, with T where the message has U.

A gene is a piece of a double helix, so a change of one base is in fact a change of a pair. An A across from a T has become a T across from an A. Volume G1 told how such changes arise, for example from a wrong base in copying that no repair has caught.

## From a place to a codon

Between a place in the gene and a codon there is a small calculation, and you will need it all through this chapter. The coding part begins at place 51. So the letter at place 51 is letter 1 of the coding part, and place 70 is letter 20.

::: example ex:g2-09-place-to-codon (Which codon does place 70 belong to?)
*Count from the start codon.* The coding part begins after 50 bases, so place 70 is coding letter $70 - 50 = 20$.

*Divide into threes.* Six codons take up $6 \times 3 = 18$ letters. Letters 19, 20 and 21 make codon 7. So letter 20 is the second letter of codon 7.

*Check with the record.* Codon 1 is ATG and codon 7 is GAG. Its second letter is A.
:::

In exon 1 you subtract 50. Later exons need more, because introns lie between them, and the letters of an intron do not count. Intron 1 has 130 bases, so in exon 2 you subtract $50 + 130 = 180$. Intron 2 has 850 bases, so in exon 3 you subtract $180 + 850 = 1030$. Letter 298 of the gene lies in exon 2. It is coding letter $298 - 180 = 118$, and this is the first letter of codon 40. We will meet it again.

## Four names for one change

@fig:g2-09-four-names shows the same fifteen base pairs under three rulers. Each ruler begins somewhere else, so the same base has several numbers.

::: figure fig:g2-09-four-names {fig=g2-09-four-names width=1 alt="Fifteen base pairs of the beta-globin gene. The upper strand reads 5' ACT CCT GAG GAG AAG 3' and the lower strand 3' TGA GGA CTC CTC TTC 5'. Three rulers above give the first, the marked and the last base: chromosome 11, 5,227,009, 5,227,002 and 5,226,995; place in the gene 63, 70 and 77; coding letter 13, 20 and 27. Below stand the codons 5 to 9: Thr, Pro, Glu, Glu, Lys. Four cards give the change of the marked pair: T to A at 5,227,002, A to T at place 70, c.20A>T, and p.Glu7Val."}
One change and its names. The framed pair is the one that differs in the gene for haemoglobin S. The numbers on the chromosome fall from left to right, because the coding strand of this gene is the reverse strand of chromosome 11. The first card gives the change on the other strand of the pair. Numbers from Ensembl release 116, genome GRCh38 [@ensembl2026].
:::

Laboratories in the whole world write such names by one set of rules, which is brought up to date from time to time [@dendunnen2016]:

| Name | What it counts | The sickle change |
| --- | --- | --- |
| c. | letters of the coding part, from the A of the start codon | c.20A>T |
| p. | amino acids of the chain, from the first methionine | p.Glu7Val |
| chromosome | bases of a fixed version of the genome | chr11, 5,227,002, T>A |
| rs number | an entry in a list of variants, with no meaning in the number | rs334 |

The sign > means "is changed to". The letter c stands for coding DNA and p for protein. A letter in an intron gets a name from the nearest coding letter. So c.92+1G>A is the first base after coding letter 92, and c.93-21G>A lies 21 bases before coding letter 93. A minus right after the c. counts back from the start codon: c.-79A>G lies 79 bases before the A of ATG.

Two traps lie in this table.

::: pitfall pit:g2-09-old-count (One codon, two numbers)
Older papers call the sickle codon number 6. Newer reports call it number 7. Both mean the same codon. The finished chain in a red cell has lost its first methionine, and the chemists of the 1950s counted from the valine behind it. The rules of today count from the methionine. So a paper from 1979 on "codon 17" speaks of codon 18. When you compare two sources, look at the letters around the change as well as at the number.
:::

::: pitfall pit:g2-09-other-strand (A to T, or T to A?)
On the list of the chromosome the sickle change reads T>A. This is right too. The rules number a chromosome along one strand, the forward strand, and beta-globin has its coding strand on the other. Ask first which strand a table prints. Then turn each base into its partner if you need to.
:::

## Is it this letter that does it?

A table of names is no evidence. How do we know that this letter causes haemoglobin S? The first step was made on protein. Chapter 4, Genes and proteins, told how Vernon Ingram cut haemoglobin into peptides and found that one of them differs, with valine in place of glutamate [@ingram1957]. At that time nobody could read a gene.

The code then gives a test. Glutamate has two codons, GAA and GAG, and valine has four, all of which begin with GT. From GAA or GAG you reach a codon for valine with one exchange: the A in the middle must become a T. So the code predicts one letter, and it predicts which one. When the gene could be read, the change was there: GAG to GTG.

The other changes at this codon are a second test. In 1958 John Hunt and Ingram found that haemoglobin C has lysine at the same place where haemoglobin S has valine [@huntingram1958]. The codons of lysine are AAA and AAG. One exchange leads from GAG to AAG, and it must be the first letter. In the record of haemoglobin C the change is c.19G>A, one letter before the sickle change. So two different neighbours of one codon give two different haemoglobins.

This does not yet explain the disease. A long way leads from a valine to a stiff fibre and then to a red cell shaped like a sickle. Volume M1 followed the first part of this way, from a side chain to the fit between proteins. What concerns us here is its first step, from a letter to an amino acid. The next section takes this step for each possible change.

::: check chk:g2-09-find-place
A change is called c.79G>A. Which codon is it in, and which letter of the codon? At which place of the gene does it lie?
:::

::: check chk:g2-09-rename
A list of the forward strand of chromosome 11 gives the change C>T at 5,227,003 in the beta-globin gene. Which place of the gene is it, what is the change on the coding strand, and which haemoglobin is it? (Use @fig:g2-09-four-names.)
:::

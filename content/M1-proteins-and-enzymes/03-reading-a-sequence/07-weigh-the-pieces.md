---
title: Weigh the pieces
---

Go back to the gel with the band of lysozyme. Today a chemist cuts the blue band out with a small knife, lets trypsin soak into the bit of gel, and puts the pieces that come out into a mass spectrometer. The next day the screen shows a row of sharp lines. There are no yellow bands and no spots. There are masses, and the masses give the order.

## A ladder of masses

Volume F3 told how [[mass-spectrometry]] weighs molecules as ions: it finds the mass $m$ divided by the number of charges $z$. A protein is too big and too sticky to be boiled into a gas. But it can fly from a fine spray of charged drops, which John Fenn and co-workers showed for whole proteins [@fenn1989].

To read a sequence, the instrument weighs twice. First it weighs all pieces from the trypsin and picks the ions of a single mass. These ions hit a thin gas, and most of them break at one peptide bond. Not all break at the same one. Then the fragments are weighed. In 1986 Donald Hunt and co-workers read pieces of a large blood protein in this way. As many as 10 to 15 different pieces came into the instrument at once, and it could pick them one by one [@hunt1986].

The fragments that keep the carboxyl end form a ladder: one residue, two residues, three residues and so on. The step from one rung to the next is the mass of one residue. So read the steps.

::: example ex:m1-03-mass-ladder (Read a piece of lysozyme)
Trypsin cuts hen lysozyme into 18 pieces. For one of them we have *calculated* the fragments that keep the carboxyl end. @fig:m1-03-mass-ladder shows them as lines. Each ion has one charge.

| Rung | $m/z$ | Step from the rung before | Residue |
| --- | --- | --- | --- |
| 1 | 175.12 | first rung | R |
| 2 | 338.18 | 163.06 | Y |
| 3 | 452.22 | 114.04 | N |
| 4 | 567.25 | 115.03 | D |
| 5 | 680.34 | 113.08 | L or I |
| 6 | 737.36 | 57.02 | G |
| 7 | 874.42 | 137.06 | H |

*The first rung* is a whole amino acid with an extra proton. It is a residue of arginine, 156.10, plus water, 18.01, plus a proton, 1.01. The sum is 175.12. That fits the rule of trypsin, which leaves R or K at the end.

*The steps* are masses of residues in a table. The ladder grows towards the amino end, so you read it backwards. The piece is H-G-(L or I)-D-N-Y-R.

*L or I?* Leucine and isoleucine have the same atoms and so the same mass. The ladder cannot tell them apart. The known sequence of lysozyme has HGLDNYR at the residues 15 to 21 [@uniprotlysozymehen].
:::

::: figure fig:m1-03-mass-ladder {fig=m1-03-mass-ladder width=1 alt="A chart with m over z from 100 to 900 on the horizontal axis. Seven vertical lines of the same height stand at 175.12, 338.18, 452.22, 567.25, 680.34, 737.36 and 874.42. Between neighbouring lines are arrows with the letters Y, N, D, L or I, G and H. The first line carries the letter R. Above the chart stands the piece as seven beads H, G, L, D, N, Y, R."}
The ladder of the piece HGLDNYR from hen lysozyme. The masses are calculated, not measured, and all lines are drawn with the same height. In a real spectrum some rungs are weak or missing, and other fragments stand between them.
:::

Some steps are close. Asparagine is 114.04 and aspartic acid 115.03. Leucine is 113.08. Lysine and glutamine differ by only 0.036. A good instrument parts them, and a poor one does not.

## Why most sequences are not read this way

A computer can do the reading faster if it knows the choices. Take the sequence of every protein of the hen, cut each of them on paper by the rule of trypsin, and calculate all ladders. Then ask which calculated ladder fits the measured one best. This search has been the usual way since the 1990s [@yates2026]. It can name thousands of proteins in one sample of cells [@aebersold2016].

Where do the sequences in the list come from? Most of them were never read from a protein. They were read from DNA, which is much easier to read, and translated by the code of the genes.

Must one still look at the protein itself? Yes, because the gene does not tell everything about the finished molecule. The gene of human insulin spells a chain of 110 residues. Cells cut off 24 at the start and take out a part in the middle, and 51 remain [@uniprotinsulinhuman]. The gene of lysozyme does not show which cysteines are joined. It does not show a phosphate or a sugar that is added later, or in how many of the molecules. Each finished form with its own cuts and additions is called a proteoform [@smithkelleher2013]. How many of them a human cell makes is an open question.

::: compare cmp:m1-03-ways-to-read (Four ways to read)
| | Yellow tag and overlap | Edman degradation | Masses | From the gene |
| --- | --- | --- | --- | --- |
| Reads | the first residue of each piece | one residue in each cycle | steps between fragments | the code in DNA |
| Limit of one run | one residue | about 60 residues | a short piece | none for one protein |
| Finds cuts and additions | some | a free or a blocked end | yes, by their mass | no |
| Cannot tell | the order in the rest | what lies far from the start | L from I | what the cell does later |
:::

::: check chk:m1-03-extra-eighty
A piece of a protein has the expected ladder up to rung 3. From rung 4 on, each line stands 79.97 higher than calculated. A phosphate group that replaces a hydrogen adds this mass. Where is the phosphate?
:::

::: check chk:m1-03-short-ladder
A ladder has the lines 147.11, 244.17 and 345.21. The residues have the masses K 128.09, P 97.05, T 101.05, V 99.07. What are the last three residues of the piece, in the right order?
:::

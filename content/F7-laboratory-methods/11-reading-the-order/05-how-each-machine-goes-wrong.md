---
title: How each machine goes wrong
---

Lay a read beside the sequence that it should have. Where they differ, only three things can have happened. A letter was *changed*, a letter was *lost*, or a letter was *added*.

```text
known     ACGTTTTTTCAGA
changed   ACGTTTTTTCGGA
lost      ACGTTTTT-CAGA
```

A changed letter hurts one place. A lost letter moves all that follow. In a gene, where three letters stand for one amino acid, the whole text behind the gap reads wrong. So for each machine you need two numbers and not one: how often it changes a letter, and how often it makes a gap. And you need to know *where*.

## Count them

The counting needs DNA whose sequence is known. For baker's yeast there is one: the strain S288C, whose genome was read long ago and has been corrected since [@ensemblf7ch11]. A laboratory put DNA of this strain into two machines, one with short reads and one with a pore [@enaf7ch11]. We took the first reads of each file, laid them along the known genome and counted.

::: example ex:f7-11-count-errors (From counts to rates)
In the short reads we compared 25,904,293 letters, and 34,309 of them were changed. The rate is $34309/25904293 = 0.001324$, or 13.2 in 10,000 letters. In the pore reads 5,181 of 2,719,483 letters were changed. That is $5181/2719483 = 0.001905$, or 19.1 in 10,000.

Now the gaps. In the short reads there are $170 + 115 + 135 + 59 = 479$ lost or added letters, 0.18 in 10,000. In the pore reads there are $1362 + 785 + 1286 + 855 = 4288$ gaps, 15.8 in 10,000. That is 85 times as many for the same number of letters.
:::

@fig:f7-11-error-map (a) puts the numbers on a map. A third row is there for the circle reads. Its numbers are from the article of 2019 [@wenger2019].

::: figure fig:f7-11-error-map {fig=f7-11-error-map width=1 alt="(a) A table of dots, errors in 10,000 letters. Short reads: changed 13.2, gap in a run 0.11, other gap 0.07. Circle reads: changed 0.8, gap in a run 21.0, other gap 1.0. Nanopore reads: changed 19.1, gap in a run 7.9, other gap 7.9. (b) Long nanopore reads: the share of runs with a wrong length, in percent, against the length of the run. It lies near 0 up to 5 letters, at 18 for 10 letters and at 65 for 12 letters."}
The map of errors, the milestone of the chapter. (a) The area of a dot is the number of errors in 10,000 letters. Short and nanopore: our count in yeast reads made public in 2026. Circle: human DNA, 2019. (b) Runs of one letter that the pore reads gave with a wrong length, from the same yeast reads.
:::

Read the map by rows. *Short reads change letters* and nearly never make a gap. *Circle reads make gaps*, and nearly all of them stand in a run, a row of the same letter. *Pore reads do both*, and their gaps divide evenly between runs and other places. But long runs are rare in a genome, so the share of the runs that go wrong tells more than the count.

::: example ex:f7-11-read-the-run-curve (Where does the pore lose count?)
Look at panel (b). Runs of five letters: the pore gave 11,408 of them right, 106 too short and 43 too long. The part that is wrong is $149/11557 = 0.0129$, or about 1 in 80.

Runs of twelve letters: 29 right, 39 too short and 14 too long. That is $53/82 = 0.646$, about two in three. The curve bends up after the five letters or so that fit into the narrow place (@ex:f7-11-flat-run).
:::

## The numbers have a date

These numbers are not laws. Each one belongs to a machine, a year, a DNA and a way of counting.

| | All errors | Source |
| --- | --- | --- |
| pore, reads of bacteria | 6 to 8 percent | study of 2021 [@delahaye2021] |
| a newer pore, known microbes | about 1 percent in the usual read | study of 2022 [@sereika2022] |
| pore and short reads, yeast | 0.35 and 0.13 percent | our count, reads of 2026 |
| short reads, seven kinds of machine | 0.09 to 0.61 percent (the middle file of each kind) | 1,943 files, study of 2021 [@stoler2021] |

Between 2021 and 2026 the pore reads became better by a factor of about 20, if one may compare such different studies. Whoever says "long reads are full of errors" should add the year.

Our own count is too kind. We could compare a read only where it fits the known genome. Of 353 pore reads 295 found a place, and the worst reads are probably among the rest. And some of the "errors" may be true: the yeast in the tube has lived on since its genome was read.

One more suspect is the copying that often comes before the machine (Chapter 9, Copying). One study asked this with a single known sequence, and its last copying step made no difference that could be seen [@pfeiffer2018].

## Count for yourself

:::: lab lab:f7-11-two-kinds-of-reads (Two kinds of reads of one yeast) {kind=data data=yeast-two-reads minutes=60 alt="A sheet of paper with a table of three rows and two columns for counted errors, a pencil drawing of a curve with one high point, and a line of letters with one N in a circle."}
You need the folder `extract` of the data set `yeast-two-reads`, a text editor and a program for tables. A read takes four lines: a name, the letters, a plus sign, and one sign for each letter that tells how sure the machine is (Volume F6).

1. *Predict.* Which machine will give the longer reads, and which one more gaps? Write it down.
2. *See the N.* Open `short.fastq` and look for the read with the number 12935 in its name. Find the N and the sign below it. Then find the N in the five reads after it, and count its place in the row.
3. *Lengths.* Take the lengths of the twelve reads of `long.fastq` from the table `placed.csv`. What is the middle value? How long are the short reads?
4. *Rounds.* In `rounds.csv` divide the wrong letters by the letters compared, for the rounds 1, 20, 50, 83, 100 and 149. Draw the six points.
5. *Kinds.* In `errors.csv` sort the errors of the long reads into three heaps: changed, in a run, other gaps. For the errors in a run, look at the length of the run.
6. *Your control.* In `fields.csv`, add up round 83 with field 1208 and without it. What does the known sequence do for you here?
::::

One read among the twelve will mislead you. Read 11 has 35 of the 72 errors, and some of them stand close together. That is why the map was drawn from all 353.

::: check chk:f7-11-lab-results
Write down your three heaps, your six points and the two results for round 83. What would you have said about the pore if you had looked at read 11 only?
:::

::: check chk:f7-11-which-machine
Two files have lost their labels. File P has 3 changed letters and 0 gaps in 2,000 letters. File Q has 1 changed letter and 5 gaps in 2,000 letters, four of them in rows of A. Which way of reading does each file probably come from? What would make you more certain?
:::

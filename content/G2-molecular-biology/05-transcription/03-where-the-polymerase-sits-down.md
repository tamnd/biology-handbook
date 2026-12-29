---
title: Where the polymerase sits down
---

Put an RNA polymerase on a piece of DNA in a test tube, and add an enzyme that cuts DNA. The DNA is chopped into bits, except where the polymerase sits. Under its body one piece survives. Wash the protein away, and you hold in your hand the stretch on which it sat.

David Pribnow did this in 1975 with a start on the DNA of phage T7. The piece was 41 to 43 base pairs long, and the first letter of the message lay inside it [@pribnow1975]. Pribnow read its sequence and laid it beside the few other starts that were known. Seven letters looked much alike in all of them, a little before the first letter of the RNA.

## Counting from the start

We need a way to name places. The first base of the message is place 1. The base before it is place -1, and there is no place 0. Places with a minus lie *upstream*, on the side from which the polymerase comes. Places with a plus lie *downstream*, on the side to which it goes. All of this is said for the coding strand.

::: definition def:g2-05-promoter (Promoter) {lean="none: a term of molecular biology"}
A **promoter** is a stretch of DNA at which RNA polymerase binds and begins to make RNA, at a fixed place and in a fixed direction.
:::

In *E. coli* two short stretches of a promoter are alike in many genes. One lies about ten bases before the start and is called the *-10 box*. The other lies about 35 bases before the start and is the *-35 box*. A promoter is not copied into the message, apart from the few letters after place 1.

## Eight real promoters

@fig:g2-05-promoter-table shows eight starts of *E. coli* from a public table. Among them are a gene for ribosomal RNA, one for a transfer RNA, and the genes for the sugar lactose, which come back in Chapter 10.

::: figure fig:g2-05-promoter-table {fig=g2-05-promoter-table width=1 alt="Eight rows of small letters, one for each promoter: lexA, recA, rrnAB P1, trp, str, tyrT, lac P1 and thr. Each row runs from place -40 to place 5. In each row two groups of six letters lie on pale blue fields, one near place -35 and one near place -10. Letters that agree with the common words stand on darker fields. Below the rows stand the common words TTGACA and TATAAT."}
Eight promoters of *E. coli*, coding strand, 5' at the left, from the table of Harley and co-workers [@harley1990]. The fields mark the pair of boxes that agrees best with the common words under our rule. Dark fields agree, pale ones do not.
:::

Is there one letter that all eight have in the same place of a box? Is there one row that has both words without a fault? *trp* has a perfect -35 box and a poor -10 box. In the second row it is the other way round: the -10 box is perfect, and the -35 box has one fault.

So what are the "common words"? Count. @fig:g2-05-column-counts shows the result.

## The most common letter at each place

::: figure fig:g2-05-column-counts {fig=g2-05-column-counts width=1 alt="A bar chart with 57 bars, one for each place from -50 to 7. The height is the number of promoters, out of 53, that have the most common base at this place. Most bars are between 16 and 26 high. Three bars at the places -36, -35 and -34 are 42 or 43 high and carry the letters T, T and G. Around place -10 a group of bars is about 30 high, with the letters A and T."}
How often the most common base stands at each place, in 53 promoters. By chance the highest of four counts would be about 16 to 20. The table was laid so that the -35 boxes stand under each other, and this makes the three tall bars taller.
:::

Lay the 53 promoters of the table under each other and count each column. In most columns the four letters are mixed. In two regions one letter leads. Around place -35 it is TTG and then, more weakly, ACA. Around place -10 it is a mixture of A and T, because the box does not lie at the same distance from the start in all genes.

Now slide each promoter so that its own -10 box lies under the others, and count again. The box reads T A T A A T, with 43, 46, 32, 38, 33 and 47 of 53 for the six letters.

::: definition def:g2-05-consensus (Consensus sequence) {lean="none: a term of molecular biology"}
A **consensus sequence** gives for each place the letter that is most common there in a set of sequences that do the same work.
:::

For the starts of *E. coli* it is TTGACA, then 17 other letters, then TATAAT. In a table of 263 promoters, Calvin Harley and Robert Reynolds found 16 to 18 letters between the boxes in 92 percent [@harley1987].

A consensus is an average, and no gene has to have it. In our 53 promoters no one has all twelve letters. The best four have eleven, and the mean is 8.5. This answers your second prediction: none.

## Are the boxes needed?

Likeness is a hint and no proof. The better test is to change a letter and see what happens. In 1983 Diane Hawley and William McClure put together 98 such mutations from many laboratories [@hawley1983]. Mutations that lowered the reading of the gene made the boxes *less* like the consensus. Mutations that raised it made them *more* like it. With few exceptions the letters outside the boxes did not matter.

Martha Mulligan and co-workers then turned likeness into a score. They measured in the test tube how fast polymerase settles on many promoters. The rates ran over a range of ten thousand, and the score foretold them to a factor of about four [@mulligan1984]. Some genes are read in each second and some once in a generation, and part of the difference is written in these letters.

::: principle prin:g2-05-strength (Boxes set how often a gene is read) {scope="bacterial promoters for the main sigma factor" evidence=ev:g2-05-boxes-not-enough}
The nearer the two boxes and their distance come to the consensus, the more often polymerase starts there, if nothing else helps or hinders it.
:::

## Now try it yourself

Our rule gives one point for each letter that agrees with TTGACA and one for each that agrees with TATAAT. So a pair of boxes has from 0 to 12 points.

::: lab lab:g2-05-find-the-boxes (Find the boxes) {kind=data data=ecoli-promoters minutes=40}
*Question.* Can you tell a promoter from any other piece of the same genome by its two boxes?

*Your prediction.* Six pieces stand below. Three are promoters, and three were drawn by chance from the genome. How many will you get right?

```text
P1  CCGTTTATTTTTTCTACCCATATCCTTGAAGCGGTGTTATAATGCCGCGCCCTCGAT
P2  AAATGGCGGTAACGGCGAGCAATTCTTTTGGGGAGTGCGCCGACTTGTGCAACAGTT
P3  TCCAGTATAATTTGTTGGCATAATTAAGTACGACGAGTAAAATTACATACCTGCCCG
P4  TGAATCTCAACCGCTTCGACCTCGCCATGCTGAAACCGTTTATGCCAGAAACCACTC
P5  AGGGGCAAGGAGGATGGAAAGAGGTTGCCGTATAAAGAAACTAGAGTCCGTTTAGGT
P6  GGCTTGCGACATTCCTGACAACGTCAGGGCAGCCAAACCGGCTTTCAGCACCTGGCG
```

Each piece has 57 letters, from 5' to 3'. In a promoter, letter 51 would be place 1.

*You need* a strip of paper with two windows of six letters, with 17 letters between them. Write TTGACA under the first window and TATAAT under the second.

*Work.*

1. Lay the strip on P1, so that the second window begins at letter 34. Count the letters that agree in both windows.
2. Move the strip by one letter and count again, until the second window begins at letter 43.
3. Do the same with strips that have 15, 16, 18 and 19 letters between the windows. Write down the best score of all.
4. Do this for the other five pieces. Then name the three that you take for promoters.
5. Open the data folder. The file `scores.csv` tells how many of the 53 promoters and how many of 10,000 random pieces have each score. Draw both as shares of their total.

*What could be wrong.* You try 50 positions on each piece and keep the best. So even a random piece gets a fair score. The table was made in the 1980s from genes that people studied, which are often genes that are read much.

*Next.* Find a better rule. How would you test it without fooling yourself?
:::

## What the count says

The scores are 9, 4, 10, 7, 7 and 6. P1 stands before genes of the ribosome, and P3 before a gene of DNA repair. P2, P4 and P6 are random pieces. P5 is a real promoter, of genes for the sugar maltose, and it has the same score as the random piece P4.

::: evidence ev:g2-05-boxes-not-enough (Are two boxes enough?)
*Question.* Does a good pair of boxes tell a promoter from other DNA of *E. coli*?

*Method.* A program of this book gave each of 53 promoters its best score, with 15 to 19 letters between the boxes. It did the same with 10,000 pieces of equal length from random places of the genome of strain K-12 [@harley1990; @blattner1997].

*Control.* The letters of each promoter were shuffled and scored again. The mean fell from 8.5 to 6.6. So the score does not come from the mixture of letters by itself.

*Result.* The promoters have a mean of 8.5 points, the random pieces 6.2. Nine points or more are reached by 28 of 53 promoters and by 161 of 10,000 random pieces.

*Rules out.* That the two boxes tell nothing. It also rules out that they tell all.

*Open.* What the other half of the information is. The program does not see what a protein feels.
:::

The share of random pieces sounds small. But a genome is long.

::: estimate est:g2-05-chance-boxes (How many good boxes stand in the genome by chance?)
The genome of K-12 has 4,641,652 base pairs. Read on both strands, it has about 9,300,000 places where a -10 box could begin. A random piece tries ten of them, and 1.6 percent of the pieces reach nine points. So we expect about $9300000/10 \times 0.016 = 14900$ good pairs.

The program counted them one by one: 14,257. The genome has some 4,000 genes.
:::

So the polymerase meets more false addresses than true ones. How does a cell live with that? Several things help, and here are three.

- Other letters count too. Some promoters have a stretch rich in A and T before the -35 box, and others have two more letters before the -10 box [@saecker2011]. Our score does not know them.
- Proteins that sit on the DNA can keep the polymerase away from a place. Chapter 10, Gene control in bacteria, has examples.
- An RNA with no ribosome on it can be ended early. @sec:start-grow-and-stop tells how.

And there is a larger riddle. The polymerase by itself does not see the boxes at all.

::: check chk:g2-05-place-names
How many bases lie between place -3 and place 3, both counted?
:::

::: check chk:g2-05-up-or-down
A mutation changes the -10 box of a gene from TATGAT to TATAAT. What do you expect for the reading of the gene? And from TATGAT to CATGAT?
:::

::: check chk:g2-05-friend-finds
A friend finds TTGACA, 17 letters and TATAAT in the middle of a gene and says: "Here a second gene starts." What do you answer?
:::

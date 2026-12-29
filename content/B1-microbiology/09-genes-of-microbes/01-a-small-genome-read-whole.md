---
title: A small genome read whole
---

In September 1997 a paper with a long fold-out sheet appeared in the journal *Science*. Frederick Blattner and co-workers in Wisconsin had read the whole DNA of *Escherichia coli* K-12, letter by letter, and the sheet showed each gene as a small arrow [@blattner1997]. The strain came from human faeces, and it was kept at Stanford as a harmless strain for student classes [@tatum1947].

The record is open to all. It has been corrected since, and today it holds 4,641,652 base pairs in one circle [@enaecolik12]. We took it from the public archive and drew @fig:b1-09-genome-circle from it, with nothing added by hand.

## How to read the circle

::: figure fig:b1-09-genome-circle {fig=b1-09-genome-circle width=1 alt="A circle drawn from the open record of the genome of Escherichia coli K-12. Two dense bands of fine marks show 4,318 protein genes, the outer band for one strand and the inner band for the other. Seven triangles inside show the groups of ribosomal RNA genes, four of them close together at the upper left. Twelve blocks outside show the remains of viruses. The point where copying starts is at the upper left and the opposite point at the lower right. The scale runs clockwise from 0 to 4.5 million base pairs. At the right one stretch of 9,500 base pairs is enlarged. The genes lacA, lacY, lacZ, lacI and mhpR are arrows to the left and mhpA is an arrow to the right, with little room between them."}
The genome of *E. coli* K-12, drawn from the record U00096.3 [@enaecolik12]. The numbers inside count millions of base pairs. "Start" is the place where copying begins, and "end" is the point opposite. At the upper right one stretch is enlarged about 100 times.
:::

Start at the zero at the top, which is a choice of the people who made the map. The circle has no first letter of its own. Go round clockwise. Each fine mark is one gene for a protein, and there are 4,318 of them. The marks in the outer band are read clockwise, and those in the inner band are read the other way, from the other strand. Neither strand is "the" gene strand: 2,103 genes lie on one and 2,215 on the other.

The seven triangles mark the genes for the RNA of the [[ribosome]]. Most genes are there once. These come seven times, and a cell that grows fast needs many ribosomes.

Now look at the enlarged piece. The genes *lacZ*, *lacY* and *lacA* stand one behind the other and point the same way. *E. coli* reads them as one message, so that one switch turns on all three. Volume G2 tells how the switch works. Between one gene and the next there are only a few dozen letters.

::: example ex:b1-09-how-tight (How tight is the packing?)
*Letters for each gene.* The circle has 4,641,652 base pairs and 4,318 protein genes, so there is one gene for each $4641652/4318 \approx 1075$ base pairs.

*Letters inside genes.* Counted in the record, the protein genes cover 86.3 percent of all letters. In the rest lie the switches.

*Compare.* A human genome of about 3,100 million base pairs has about 20,000 protein genes, so one for each 155,000 base pairs. There is about 140 times more room for each gene. In our own genome only one or two letters in a hundred stand for protein [@alberts2023].
:::

So a bacterial genome is short, and it is also dense. That has a cost for whoever changes it: a random cut in it goes through a gene in more than eight of ten cases.

::: example ex:b1-09-thread-and-cell (A thread in a cell)
Each base pair adds \qty{0.34}{nm} to the thread. The circle opened out is $4641652 \times \qty{0.34}{nm} = \qty{1.58e6}{nm} = \qty{1.58}{mm}$ long.

A cell of *E. coli* is about \qty{2}{\micro m} long [@milo2015]. So the thread is about 790 times as long as the cell that holds it. It lies folded in the [[nucleoid>]], which Chapter 3 describes.
:::

## A clue in the letters

A cell copies its circle before it divides. Copying starts at one place, the *origin*. Two copying machines leave from there in opposite directions and meet on the far side. In the record the origin is a stretch near position 3,925,800, at the upper left of @fig:b1-09-genome-circle.

Can you see that place in the bare letters? In 1996 Jean Lobry counted the letters of one strand and found that G and C are not equally common in it [@lobry1996]. On one half of the circle this strand has a little more G than C, and on the other half a little less. The strand that is copied in one piece has the extra G. At the origin the roles of the two strands change, and so does the sign.

The difference is small, and in a short stretch chance hides it. Andrei Grigoriev made it visible with a sum [@grigoriev1998]. Go along the strand, add one for each G, take away one for each C, and keep the running total. Where G is ahead, the total climbs. Where C is ahead, it falls. It turns at the origin and again near the far side.

::: lab lab:b1-09-genome-in-windows (Find the origin with a pencil) {kind=data data=ecoli-genome minutes=50}
*Question.* Where on the circle does the copying start, judged from the letters and nothing else?

*Your prediction.* The strand of the record is read clockwise. Will the running total be at its highest or at its lowest at the origin?

*Safety.* This is work on paper. Nothing in it is alive.

*You need.* Squared paper, a pencil and a calculator. The table gives the letters G and C on one strand, counted by us in ten blocks of the record.

| Block | From (base pairs) | G | C |
| --- | --- | --- | --- |
| 1 | 1 | 133,865 | 125,206 |
| 2 | 500,001 | 131,543 | 123,808 |
| 3 | 1,000,001 | 128,796 | 120,692 |
| 4 | 1,500,001 | 120,471 | 126,865 |
| 5 | 2,000,001 | 121,244 | 129,844 |
| 6 | 2,500,001 | 123,135 | 131,948 |
| 7 | 3,000,001 | 123,548 | 131,915 |
| 8 | 3,500,001 | 125,755 | 130,369 |
| 9 | 4,000,001 | 132,521 | 124,618 |
| 10 | 4,500,001 | 36,559 | 34,826 |

*Work.*

1. For each block write G minus C, with its sign.
2. Add the differences one after the other and write the running total at the end of each block. Begin with 0.
3. Draw the total against the position. Join the points with a ruler.
4. Mark the highest and the lowest point. Say between which positions the origin must lie. The end of block 8 is at 4,000,000.
5. *The control.* Write the ten differences on ten slips of paper, shuffle them, and add them in the new order. How far apart are the highest and the lowest total now? Do it five times.
6. If you have a computer, open `data/B1/ecoli-genome/extract/windows.csv`. It has the same counts in 465 windows of 10,000 base pairs. Repeat steps 1 to 4.

*What could be wrong.* Ten blocks are coarse, so the turn can lie anywhere in the two blocks beside your lowest point. Ten slips are few, and some orders give a tall curve by chance. With 465 windows this hardly happens.

*Next.* In the file, calculate for each window the share of G and C together. Most windows lie near 51 percent. List those below 45, and keep the list for @sec:genes-carried-by-a-virus.
:::

With the full count of 465 windows the curve looks like @fig:b1-09-skew.

::: figure fig:b1-09-skew {fig=b1-09-skew width=1 alt="A line graph. The horizontal axis is the position in millions of base pairs from 0 to 4.6. The vertical axis is the running sum of G minus C in thousands. The line climbs from 0 to 25 at 1.55 million, marked highest, then falls to minus 14 at 3.93 million, marked lowest, copying starts, and climbs again to minus 3 at the end."}
The running total of G minus C on one strand of *E. coli* K-12, in 465 windows. We counted the letters in the record U00096.3 [@enaecolik12].
:::

The lowest point lies in the window from 3,920,001 to 3,930,000, and the origin that experiments found lies in this window. In the ten blocks the lowest total stands after block 8, at the edge of the right place. The highest and the lowest total of the full count are 39,183 apart. We shuffled the windows a thousand times with a program. The largest distance that chance gave was 11,597. So the slope belongs to the order of the windows, and not to luck.

The counts do not show *why* the strands differ. A common explanation is that the two are copied in different ways and so collect different changes.

Twelve blocks stand outside the circle in @fig:b1-09-genome-circle. The people who read the genome named them as remains of viruses. This is the first sign that not all of this DNA came from the mother cell.

::: check chk:b1-09-cut-in-the-circle
A made-up piece of DNA lands at a random place in the genome of *E. coli* K-12. How likely is it that it breaks a gene for a protein? Would the answer be similar in a human cell?
:::

::: check chk:b1-09-other-strand
Suppose you had used the other strand in the lab, read in the same clockwise order. What would the curve look like, and where would the origin be?
:::

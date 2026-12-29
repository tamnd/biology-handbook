---
title: Cut and paste
---

Forty years after the first spots, a molecule was on the bench: a piece of DNA from a maize plant with an Ac in its *Wx* gene. Roger Pohlman, Nina Fedoroff and Joachim Messing read its sequence in 1984 [@pohlman1984]. The sequence is in a public archive, and anybody can look at it [@enak01964]. Let us read what stands at the two ends of the mobile piece. That is where it was cut and joined.

## Two ends that match

Here is the upper strand, with the element between the two bars:

`5'-CCGCAGCTCATGGAGA | TAGGGATGAAA ... TTTCATCCCTG | CATGGAGATGGTGGAG-3'`

Look first inside the bars. The element begins with TAGGGATGAAA. It ends with TTTCATCCCTG. Write the other strand of that end from 5' to 3', and you get CAGGGATGAAA. That is the beginning again, but for one letter. So each end looks the same when you come from outside. Such a pair is called [inverted repeats]{.idx}.

Now look outside the bars. On the left stands CATGGAGA, and on the right CATGGAGA stands again. These eight letters belong to the *Wx* gene, and in a gene without Ac they stand there once. The element brought its ends with it. The repeat of the eight it made on arrival.

Between the ends lie about 4,560 base pairs. They hold one gene, for a protein of about 840 amino acids [@pohlman1984].

::: definition def:g2-14-transposase (Transposase) {lean="none: a term of biology"}
A **transposase** is an [[enzyme]] that binds to the ends of a transposable element, cuts it out of the DNA and joins it to a new place.
:::

That explains the odd pair of the maize plants. Fedoroff, Susan Wessler and Mavis Shure had compared Ac with two Ds elements in 1983. One Ds was an Ac that had lost about 200 base pairs from the middle, and another had only 2,000 base pairs left [@fedoroff1983]. Both lack a part of the gene for the transposase, so they cannot make it. But they have both ends. If an Ac somewhere in the same nucleus makes the enzyme, it binds the ends of the Ds and moves it too.

::: check chk:g2-14-one-end-lost
A third element has a whole gene for the transposase and has lost one of its two ends. Can it move? Can it make a Ds move?
:::

## The move in four steps

@fig:g2-14-cut-and-paste shows an element on its way from one place to another. The cuts are made by water and the joins by the free OH group at each 3' end, as in other work on DNA.

::: mechanism mech:g2-14-cut-and-paste (A piece of DNA is cut out and joined elsewhere)
1. *Bind.* Copies of the transposase bind to both ends of the element and to each other. The DNA between the ends becomes a loop.
2. *Cut out.* The enzyme cuts both strands at each end. The element comes free, still held by the enzyme. The gap that it leaves behind is closed by the repair of the cell.
3. *Cut in.* At the new place the enzyme cuts the two strands eight base pairs apart. It joins the 3' ends of the element to the 5' ends of the cut.
4. *Fill.* On each side a stretch of eight letters now has only one strand. A DNA polymerase fills in the partner, and a DNA ligase closes the last gaps.

::: figure fig:g2-14-cut-and-paste {fig=g2-14-cut-and-paste width=1 alt="Four panels. 1, bind: a double strand of DNA makes a loop whose two ends are held by two plum-coloured enzymes. 2, cut out: the loop with its enzymes is free, and the old DNA has a gap. 3, cut in: a new stretch of DNA is cut with a step of eight letters, CATGGAGA on the upper strand on the one side and its partner on the other, and the element is joined between them. 4, fill: both sides have two strands, and CATGGAGA stands at the left and at the right of the element."}
The move in four steps. The letters are those of the target in the *Wx* gene of maize. The new strands in the last panel have the colour of new DNA. The element is drawn much too short.
:::
:::

::: definition def:g2-14-target-site-duplication (Target-site duplication) {lean="none: a term of biology"}
A **target-site duplication** is a short stretch of the target that stands on both sides of an inserted element, because the target was cut with a step and both sides were filled in.
:::

It is a signature. Where you see the same few letters on both sides of a piece of DNA, the piece has probably come from elsewhere. The length belongs to the enzyme: it is eight for Ac and its relatives. In one maize genome a search for the right ends with eight repeated letters outside found 903 elements of the Ac and Ds kind [@du2011].

::: example ex:g2-14-read-the-scar (Finding the old place)
Take the sequence at the start of this section and find how the *Wx* gene read before the element came.

*Take out the element.* What is left is CCGCAGCTCATGGAGA followed by CATGGAGATGGTGGAG.

*Take out one of the two copies.* CATGGAGA stands twice, and the gene had it once. So the old gene read

`5'-CCG CAG CTC ATG GAG ATG GTG GAG-3'`

*Check with the protein.* In groups of three this is the message for Pro, Gln, Leu, Met, Glu, Met, Val, Glu. The enzyme that *Wx* makes does have these eight in a row. With the element in the gene, the enzyme is not made, and the starch stains red-brown.
:::

## What stays behind

When Ac or Ds leaves, it often leaves its duplication in the gene, with one or a few letters changed or lost at the join. That is its [footprint]{.idx}. A footprint of eight letters in the coding part of a gene shifts the [[reading-frame>|reading frame]], so the gene stays broken. A footprint of six adds two amino acids, and the protein may still work. McClintock saw both kinds in the kernels: some spots came back dark, and others in paler shades [@mcclintock1953].

So cut and paste is not clean. An element that has left can still be read from its scar. You will use that in an exercise.

## How can cutting and pasting make more?

A file that you cut from one folder and paste into another is still one file. Then why does maize have hundreds of such elements? One answer lies in the time of the move. Jychian Chen, Irwin Greenblatt and Stephen Dellaporta followed single moves of Ac in the coloured skin of maize kernels. Ac moved mostly while the chromosome was being copied or shortly after [@chen1992].

::: example ex:g2-14-two-become-three (One moves, and there is one more)
A chromosome with one Ac has been copied where Ac sits. How many Ac do the two daughter cells get, if one of the copies now moves to a stretch of DNA that is still to be copied?

*Before the move.* Two copies, one on each of the two sister strands: 2.

*The move.* One copy leaves its place and lands in DNA that has not been copied yet: still 2.

*After the rest is copied.* The copy that moved is copied with its new place, so it counts twice. The copy that stayed counts once: $1 + 2 = 3$.

Without the move there would be 2. The enzyme only cut and pasted. The extra copy was made by the ordinary copying of the cell.
:::

This does not happen each time. Averaged over many moves the number grows slowly, and elements are also lost. In a plant cell or an animal cell cut and paste elements are common, but most genomes are filled by another kind (@sec:copy-and-paste-elements).

## Bacteria have them too

In *Escherichia coli* some mutations of the late 1960s would not fit any rule. They broke a gene and all genes behind it in the same operon, and they went back to normal now and then. James Shapiro showed in 1969 that such mutants had extra DNA in the gene [@shapiro1969]. The pieces are called insertion sequences. They are short and carry little more than a transposase and two ends.

Two of them can move as one unit, with what lies between them. If that is a gene that protects from an antibiotic, the gene travels too, from chromosome to [[plasmid]] and with the plasmid from cell to cell. That is one way in which resistance spreads among bacteria, and one reason to keep antibiotics for the cases that need them [@griffiths2020].

## A jump on paper

::: lab lab:g2-14-paper-jump (Which cut leaves a signature?) {kind=home kit=kitchen hazard=1 minutes=50 replicates=5 people=none adult=false control="five targets that are cut straight across instead of with a step"}
*Question.* Does the repeat on both sides of an element come from the element, or from the way in which the target is cut?

*Your prediction.* You will put the same element into ten targets, five with a stepped cut and five with a straight cut. For each kind write down how many letters will be repeated on both sides.

::: safety
Scissors: cut away from your fingers, and use a pair with round tips if a child helps. The paper goes into the paper bin.
:::

*You need.* Squared paper, scissors, clear tape, a pencil, a red pen and a coin.

*Steps.*

1. Make ten targets. Each is a strip of two rows of 16 squares. Fill the upper row by tossing the coin twice for each letter: heads heads is A, heads tails is C, tails heads is G, tails tails is T. Write the partner of each letter in the lower row. Mark 5' and 3' at the ends.
2. Make ten elements. Each is a strip of two rows of six squares, coloured red, with its two ends marked.
3. Put the targets into a bag, draw five, and mark them S for step. The other five get an I for straight.
4. For S: cut the upper strand after letter 6 and the lower strand after letter 10. Between them cut along the line between the rows. Pull the halves apart. Each half now has four letters with no partner.
5. Tape an element between the halves so that its two rows meet the two rows of the target. On each side four squares are empty. Fill them with the right partners, in red.
6. For I: cut both strands after letter 8 and tape the element in.
7. Read the upper row of each strip. Which letters stand directly to the left of the element and again, in the same order, directly to the right of it? Look for the longest such repeat.

*Your table.* One line for each strip: number, S or I, the letters at the left, the letters at the right, length of the repeat.

*What to do with the numbers.* Write the five lengths of each kind in a row and compare. With a step of four, each S strip must have a repeat of at least four letters. For I count how many have none.

*What could be wrong.* A repeat can come by chance. After a straight cut one letter is repeated in 1 strip of 4, and four letters in 1 strip of 256. So a repeat of one letter means nothing. If an S strip has no repeat, look for a wrong partner in the filled squares.

*Cleaning.* Collect the scraps of paper and tape.

*What next.* Cut an element out again so that both repeats stay in the target, and read the footprint. How many letters has the target gained? Is the reading in groups of three the same as before?

We have not tried this lab with our own kit. The rule is that of the enzymes, and the paper version is ours.
:::

::: check chk:g2-14-signature-length
A piece of DNA in a fly gene has the letters GTCTAGAC at its left and at its right. A colleague says that the eight letters are the ends of the element. What do you look at to decide?
:::

::: check chk:g2-14-late-move
In a plant, Ac moves in a cell long after its chromosomes have been copied, and lands in another chromosome. How many Ac are there after the move, and after the next round of copying?
:::

---
title: Counting proteins in a cell
---

A drop of blood of \qty{0.05}{ml} holds about 250 million red cells. Take one of them. It has thrown out its nucleus and most of its other parts, and it is packed with one protein. How many molecules of haemoglobin are in it?

You have all that you need. A red cell has a volume of about \qty{100}{\micro m^3} [@sender2016]. In a litre of its inside there are about 330 grams of haemoglobin [@erickson2009].

::: estimate est:m1-01-haemoglobin-in-a-cell (How much haemoglobin is in one red cell?)
The volume is \qty{100}{\micro m^3}, and that is \qty{1e-13}{L}. So the mass of haemoglobin is
$$ \qty{330}{g/L} \times \qty{1e-13}{L} = \qty{3.3e-11}{g}. $$
With \qty{64500}{g/mol} the number of molecules is
$$ N = \frac{\qty{3.3e-11}{g}}{\qty{64500}{g/mol}} \times \const{N_A} = 3.1 \times 10^{8}. $$
That is 310 million, and each can carry four molecules of oxygen.
:::

In Volume C1 you counted all the proteins of a bacterium and found about three million (@est:protein-count). The red cell has a hundred times as many of one kind. So the next question is not how many proteins a cell has. It is how many of *each*.

::: definition def:m1-01-copy-number (Protein copy number) {lean="none: a name for a count, not a statement of mathematics"}
The **protein copy number** of a protein in a cell is the number of its molecules in that cell. It belongs to one kind of protein, one kind of cell and one state of the cell. For a protein of several chains, say whether you count chains or whole molecules.
:::

## From a few to a hundred million

The copy numbers of one cell do not lie close together. @fig:m1-01-copies puts some on a scale on which each step is ten times the one before.

::: figure fig:m1-01-copies {fig=m1-01-copies width=1 alt="A scale of copies per cell from 1 to one thousand million, each step ten times the one before. Two horizontal bars show ranges: proteins of baker's yeast from below 50 to above one million; proteins of a human cell line from about 1 to 20 million. A point shows haemoglobin in one red cell at 310 million. A second point, at 3 million, marks all proteins of one E. coli cell together."}
Copies of one protein in one cell, on a scale of tens. The bars show from the rarest to the commonest protein that was counted. Yeast: [@ghaemmaghami2003]. Human cell line U2OS: [@beck2011]. The open point is for comparison: all protein molecules of one *E. coli* cell together [@milo2013].
:::

A protein with a million copies often holds the cell in shape, makes other proteins, or handles sugar in bulk. A protein that switches a gene has a few places on the DNA to go to, and a small number of copies serves for that.

::: example ex:m1-01-one-copy-concentration (Is one copy much or little?)
What is the concentration of a protein with one copy in a bacterium? The cell has a volume of \qty{1}{\micro m^3}, which is \qty{1e-15}{L}. One molecule is $1/N_\mathrm{A} = \qty{1.7e-24}{mol}$. So
$$ c = \frac{\qty{1.7e-24}{mol}}{\qty{1e-15}{L}} = \qty{1.7e-9}{mol/L}. $$
That is 1.7 nanomoles in a litre. Take this number with you, for it turns copies into concentrations at once. A thousand copies in this cell are 1.7 micromoles in a litre.

In a human cell of \qty{4000}{\micro m^3} the same one copy is 4,000 times more dilute. So the copy number says little until you know the size of the cell.
:::

## How do you count something that you cannot see?

::: evidence ev:m1-01-yeast-census (How many copies of each protein does a yeast cell have?)
*Question.* Which proteins does a growing cell of baker's yeast make, and how many copies of each?

*Method.* Sina Ghaemmaghami and co-workers made thousands of strains of yeast. In each strain one gene got the same short addition at its end, so that its protein carried the same tag. One antibody that holds on to the tag then finds every one of the proteins, one strain at a time [@ghaemmaghami2003].

*Control.* The tag is the same for all. So a stronger signal means more copies, and not a better antibody. Each gene stayed in its own place with its own switches, so that the cell made the protein as it does without a tag.

*Result.* About 80 percent of the proteins could be seen in cells that grew in a rich food. The copy numbers ran from fewer than 50 to more than a million in a cell.

*Rules out.* That a cell makes all its proteins in like amounts. The commonest have more than twenty thousand times the copies of the rarest.

*Open.* A tag can change how long a protein lasts, and one that is not seen may be missing or only rare. And the numbers are means over millions of cells. Two sister cells can differ.
:::

A second way needs no tag. Cut all proteins of the cells into short pieces, weigh the pieces in a mass spectrometer, and compare their signals with those of known amounts. Chapter 3, Reading a sequence, shows how the weighing works. Martin Beck and co-workers did this with a line of human cells that grow in dishes. They found about 10,000 kinds of protein, and copy numbers of up to 20 million, over seven steps of ten [@beck2011].

How many kinds can a human being make? In 2023 a large project listed 19,750 predicted proteins, and 18,407 of them had been seen as protein, 93 percent [@omenn2023]. The others may be rare, or made only for a short time, or not made at all.

## What a cell spends its protein on

Count by mass and not by copies, and you see where the building material goes. In fast-growing cells of *E. coli* and of yeast, the proteins of the ribosome make up 10 to 20 percent of all protein. In lines of human cells they are below 5 percent. The enzymes that take sugar apart for energy make up 17 percent in yeast. The threads that hold up the cell come to more than 15 percent in one human line [@liebermeister2014].

A cell that doubles in twenty minutes needs many machines that make protein. A cell that grows slowly can spend more on other things. So the list of copy numbers is like the bill of a household: it tells you how the cell lives.

::: check chk:m1-01-thousand-copies
A protein has 3,000 copies in an *E. coli* cell of \qty{1}{\micro m^3}. What is its concentration? Which share of the three million proteins of the cell is it?
:::

::: check chk:m1-01-not-seen
In the yeast census a protein gave no signal. Name three explanations.
:::

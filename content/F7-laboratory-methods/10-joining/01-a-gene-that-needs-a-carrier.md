---
title: A gene that needs a carrier
---

Hold a packet of dry baker's yeast in your hand. Each grain holds many thousands of cells, and in each cell lies one copy of the gene *HSP104*, or two. You own billions of copies, and you cannot do one experiment with them. The gene is too rare in too much of everything else.

How rare? The gene is a line of letters that spells a protein of 908 amino acids. Three letters stand for one amino acid, and three more say "stop". So the line has $3 \times 908 + 3 = 2727$ letter pairs. One full set of yeast DNA has about 12,068,000 [@goffeau1996]. That is one letter of the gene in about 4,400.

::: example ex:f7-10-a-microgram-of-one-gene (How many cells hold a microgram of one gene?)
*Question.* You want \qty{1}{\micro g} of the gene *HSP104*, one millionth of a gram. How many yeast cells with one copy each would you have to collect?

*Step 1. The mass of one copy.* A letter pair weighs about \qty{650}{g/mol}. So one mole of the gene weighs $2727 \times 650 = 1\,772\,550$ grams. A mole has $\const{N_A}$ copies, so one copy weighs $\qty{1772550}{g/mol}/\const{N_A} = \qty{2.94e-18}{g}$.

*Step 2. The number of copies.* $10^{-6}/(2.94 \times 10^{-18}) = 3.4 \times 10^{11}$, or 340 billion.

*Step 3. The rest of the DNA.* The gene is one part in $12\,068\,000/2727 = 4425$. With each microgram of the gene come more than four thousand micrograms of other DNA.

*Answer.* All copies from about 340 billion cells.
:::

## Two ways to make much from little

One way you know from Chapter 9, Copying. The [[polymerase-chain-reaction|polymerase chain reaction]] copies the stretch between two short primers again and again. It is fast, and it gives much DNA. But a tube of copies is a dead end in three ways. It gets empty. It holds many slightly different molecules, for each copying makes a few mistakes. And DNA in a tube makes no protein.

The other way is to let living cells do the copying. A bacterium such as *Escherichia coli* copies all its DNA before it divides, with few mistakes, and it needs little more than broth and warmth. After thirty rounds one cell has become about a billion. If the gene lies in the cell and is copied with the rest, there are at least a billion copies of it. All of them descend from one molecule. That is what *clone* means: a group with one common ancestor.

::: definition def:f7-10-molecular-cloning (Molecular cloning) {lean="none: a way of working, not a statement with a proof"}
**Molecular cloning** is the joining of a piece of DNA to a carrier that cells copy, followed by the growth of many cells from one cell that took the joined molecule up.
:::

Why not throw the gene into the bacteria as it is? In a bacterium enzymes usually eat a loose piece of DNA from its ends. Even if it lasts, the cell does not copy it. Copying begins only at certain stretches of letters, and most genes have none. With each division the piece is left behind in one cell among more and more.

## Three parts of a carrier

Many bacteria carry small rings of DNA beside their main ring. Such a small ring is called a *plasmid*. It has its own start of copying, so the cell copies it and hands it on. If a gene is joined into the ring, the gene travels with it. @fig:f7-10-carrier shows the three parts that a ring needs for this work, and what goes wrong without each.

::: figure fig:f7-10-carrier {fig=f7-10-carrier width=1 alt="Left, a large grey ring that is open at the top. A blue piece with an arrowhead hangs above the gap: the place for the insert. An open circle at the lower right is the start of copying. A striped orange arrow at the lower left is the mark to choose by. Right, three cards. No start: a cell with one ring divides, and one of the two new cells has no ring. No mark: five cells look alike, and one of them holds a ring. No place: a ring whose striped orange arrow is cut in two by a blue piece."}
The three parts of a carrier, and what is lost without each. Without a start the ring is not copied. Without a mark nobody finds the few cells that hold it. Without a place of its own the insert lands in a part that is needed. A drawing: a real ring is a thread that coils in the water, and the parts are not to scale.
:::

*A start of copying.* This stretch of letters is where the cell's copying machine begins. It also sets how many rings a cell keeps: a few with one start, some hundreds with another.

*A mark to choose by.* Few cells take a ring up, as you will see in @sec:blue-white-and-green-colonies. The usual mark is a gene that lets the cell grow on food with a certain [[antibiotic>|antibiotic]] in it. Cells with no ring do not grow there. So the mark does not find the rare cell. It takes away all the others.

*A place for the insert.* The ring must be opened somewhere to take the new piece in. If it opens in the start or in the mark, the ring is useless afterwards. So a carrier has a short stretch that nothing depends on, and enzymes can open the ring there and at no other place.

::: definition def:f7-10-cloning-vector (Cloning vector) {lean="none: named by its parts and its use"}
A **cloning vector** is a DNA molecule that carries a joined piece into cells and is copied there. It has a start of copying, a mark to choose by, and a place for the insert.
:::

In 1973 Stanley Cohen, Annie Chang, Herbert Boyer and Robert Helling joined two such rings in a tube, and bacteria grew with the joined ring and with the marks of both [@cohen1973]. Volume G2 tells how they did it, and how people then argued about what should be allowed.

Back to *HSP104*. Say that one bacterium with 100 rings of the gene divides thirty times. That gives $2^{30} \times 100 = 1.07 \times 10^{11}$ copies, about \qty{0.3}{\micro g} of the gene. It came from one cell and a small tube of broth, and there is no other yeast DNA in it. The number of rings is an assumption here.

::: check chk:f7-10-three-parts
Three carriers are each broken in one part. What do you see on a dish with the antibiotic in each case?

1. The start of copying is missing.
2. The gene against the antibiotic is missing.
3. The piece was joined into the middle of the gene against the antibiotic.
:::

::: check chk:f7-10-tube-or-colony
You want to measure how fast a yeast protein breaks down heat-damaged clumps, and you need a thousandth of a gram of the protein. Why is a tube of copies from the polymerase chain reaction not enough, and what does a carrier in a cell add?
:::

---
title: Insulin, enzymes and steel tanks
---

In 1981 a maker of insulin needed 8,000 pounds of pancreas from animals for one pound of the hormone. The glands came from about 23,500 pigs and cattle, and the insulin lasted some 750 people for one year [@fda100insulin].

That is $23500/750 = 31$ animals for each person and year. A year later another insulin was approved. It was made by bacteria.

## A message in letters that all cells read

Insulin is a [[protein>]], a small one: 51 amino acids in two chains. The A chain has 21 and the B chain 30. Two bridges of sulfur hold the chains together, and a third lies inside the A chain [@baeshen2014].

How can a bacterium make it? It has no use for the hormone. But it has ribosomes, and it reads the same [[genetic-code>]] as you do. So a gene for insulin is a message that a bacterium can read.

Each amino acid needs three bases, so the 51 amino acids need $51 \times 3 = 153$. In the seventies chemists could already make short pieces of DNA by hand.

A human gene copied straight from a chromosome holds stretches that human cells cut out of the message, and bacteria do not do that. So the two genes were written new, letter by letter, from the list of amino acids.

::: evidence ev:b1-16-goeddel (Can a bacterium make a human hormone?)
*Question.* If *Escherichia coli* gets genes for the two chains, will it make them, and can they be joined to insulin?

*Method.* David Goeddel, Dennis Kleid, Keiichi Itakura, Arthur Riggs and co-workers put a synthetic gene for each chain into a harmless laboratory strain, one chain in each culture. Each gene was tied behind a gene of the bacterium itself. So the cell made one long protein with a chain of insulin at its end. The chains were cut off, cleaned and mixed, so that the bridges could form [@goeddel1979].

*Control.* We have read the summary only, and it does not list the controls. A fair one is the same cells and steps without the insulin gene.

*Result.* After the mixing, a test that recognises insulin found it.

*Rules out.* That a human hormone can be made only in cells of an animal.

*Open.* The test of 1979 showed insulin in small amounts. To make it in tanks, pure enough, took more years. In October 1982 the first such insulin was approved in the United States [@fda100insulin].
:::

@fig:b1-16-insulin shows the principle. Volume F7, Laboratory Methods, has the way that genes are joined, and Volume B3, Microbial Genetics and Horizontal Gene Transfer, the way that cells take DNA up.

::: mechanism mech:b1-16-gene-to-hormone (From a gene to a drug, in principle)
1. *The message.* The gene is written in letters and set into a small ring of DNA, beside a switch that the host cell obeys.
2. *The cell.* A harmless host cell takes up the ring. Cells that have it are picked out and stored as a pure line.
3. *The tank.* The line grows from a flask to a tank, as Hansen's yeast did. When there are many cells, the switch is turned on.
4. *The hormone.* The protein is taken out, folded into its right form, cleaned of all else and tested. A protein with the right order of amino acids and a wrong fold does not work.

::: figure fig:b1-16-insulin {fig=b1-16-insulin width=1 alt="Four panels. 1, the message: a small ring of DNA with one arc in the accent colour. 2, the cell: a rod shaped bacterium with its own loop of DNA and three small rings. 3, the tank: many small rods, a stirrer, air bubbles and a cooling jacket. 4, the hormone: a chain of 21 beads and a chain of 30, joined by two bridges, and a third bridge inside the short chain."}
From a message to a hormone. The accent colour marks the message and its product. In panel 4 each bead is one amino acid, 21 in the A chain and 30 in the B chain, and the lines are the three bridges. Not to scale.
:::
:::

The fold is the hard part. *Escherichia coli* makes the foreign protein so fast that it clumps in the cell, and the chains must be folded again outside. Baker's yeast folds the protein in its own rooms and sends it out into the liquid. Today both species make insulin [@baeshen2014].

## Enzymes by the tonne

Enzymes are needed in larger amounts, and microbes made some of them long before the tanks.

*Koji.* In East Asia cooks let the mould *Aspergillus oryzae* grow on steamed rice or soya for sake, miso and soy sauce. A mould gets its food outside its body, so it sends out enzymes that cut starch and protein.

*Washing powder.* An enzyme that cuts protein takes a stain of egg or blood out in warm water. Many powders hold a *subtilisin*, an enzyme with which *Bacillus* or its relatives cut protein in their surroundings [@maurer2004].

*Rennet.* The gene for chymosin of a calf was put into microbes, and the United States approved such chymosin about 1990 [@flamm1991]. The cheese maker of @sec:milk-that-became-cheese gets the same enzyme without the calf.

The mould and *Bacillus* give what they make anyway. The third microbe makes something that is of no use to it. A cell in the tank that loses the gene divides a little faster, and after many doublings its descendants may be the majority, like the wild yeast of @ex:b1-16-the-guest-in-the-vat. So a factory goes back to the stored line again and again, and it turns the switch on only late.

## Why a tank is not a large flask

A line that works in a one-litre flask is moved to a tank of a hundred thousand litres. The cells and the food are the same, yet it often fails. Why?

::: example ex:b1-16-flask-and-tank (Surface and volume once more)
Keep the form and make the volume $10^5$ times larger, from \qty{1}{L} to \qty{100000}{L}. Each length grows by the cube root, $10^{5/3} = 46.4$. The surface grows by $46.4^2 = 2154$.

So each litre has $100000/2154 = 46.4$ times less surface than before. The cells in each litre make as much heat as in the flask, but it has 46 times less wall to leave through.

*Compare with the heap.* In the model of the compost heap the difference to the air grew with the length. A flask that sits at half a degree above the air would become a tank at $0.5 \times 46.4 = 23$ degrees above it. The cells would die of their own heat.
:::

What is good for compost is a danger here, so a large tank has cold water in its jacket and in pipes inside. Air is the second problem. Oxygen dissolves poorly in water, and in a dense culture it is used up within seconds. The tank blows in sterile air and breaks it into fine bubbles with a stirrer.

The third problem is guests. All that goes in is sterilised, and the air passes a filter (Chapter 8, Kill, stop or keep out).

::: check chk:b1-16-longer-message
A growth hormone has 191 amino acids in one chain. How many bases does its message need without the start and stop signs? Which step of making it is easier than for insulin with its two chains?
:::

::: check chk:b1-16-late-switch
Why does a maker turn on the switch for the foreign gene only when the tank is full of cells?
:::

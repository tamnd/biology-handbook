---
title: A green glow in a worm
---

Touch a small worm on a dish with an eyelash, and it backs away. The worm is *Caenorhabditis elegans*, about a millimetre long and clear as glass. Six cells of its body feel this gentle touch [@goodmansengupta2019]. In the laboratory of Martin Chalfie at Columbia University people had found genes that these cells need. One of them, *mec-7*, makes a building block for the stiff tubes inside the cells. In which cells is this gene at work?

In 1989 there were three ways to ask, and each one began with a dead animal. You could bring in an [[antibody>|antibody]] or a coloured probe, but first the skin had to be opened. You could join the switch of the gene to an enzyme that makes a blue dye. And in a dead animal you see one moment only.

On 25 April 1989 Chalfie heard a talk about animals that glow, and in it the speaker named a jellyfish protein that shines green with no helper [@chalfie2008nobel]. The worm is transparent. If its own cells made this protein, one would only have to look.

## The idea: borrow a switch

A gene has two parts that matter here. One part spells the protein. In front of it lies a stretch that decides in which cells and when the gene is read. We call it the switch; most of it is called the *promoter* in books. Every cell of a worm has all the genes. A gene is at work only where its switch is on.

So leave the switch and swap the rest, as @fig:f7-10-swap shows. Put the switch in front of a gene whose protein you can see. Then you see the switch at work.

::: definition def:f7-10-reporter-gene (Reporter gene) {lean="none: named by its use in an experiment"}
A **reporter gene** is a gene whose product is easy to see or to measure, and which is joined to the switch of another gene. Its product shows where and when that switch is on.
:::

::: mechanism mech:f7-10-the-swap (How a reporter shows a cell)
1. At home, the switch of the touch gene lies in front of the touch gene. The cell reads the gene when the switch is on.
2. In a ring, the same switch is joined to the gene of green fluorescent protein. The touch gene stays out.
3. In a touch cell, proteins that belong to this kind of cell sit on the switch. The cell reads the gene behind it, makes the green protein, and glows in blue light.
4. In another cell the ring is there too. Nothing sits on the switch, the gene is not read, and the cell stays dark.

::: figure fig:f7-10-swap {fig=f7-10-swap width=1 alt="Four panels. a: a line of DNA with a striped orange switch and a blue gene behind it. b: the same switch, now with the green gene of the glowing protein behind it. c: a cell with the new DNA; a dark round protein sits on the switch, and three green barrels with rays float in the cell. d: another cell with the same DNA; nothing sits on the switch and there is no barrel."}
A borrowed switch in four pictures. The barrels are drawn much too large beside the DNA and the cell. What glows is the green protein and not the protein of the touch gene, which is not in this ring.
:::
:::

The protein itself is a barrel of 238 amino acids, about 42 Å long and 24 Å wide, with the glowing group inside [@ormo1996]. It takes blue light in and gives green light out, as Chapter 8, Light, tells. For the worm one point decides everything: does the chain make its glowing group by itself? Many people then believed that the jellyfish had a special enzyme for it. If so, the gene would give a dark protein in any other animal.

## How do we know? Bacteria first, then the worm

::: evidence ev:f7-10-gfp-in-a-worm (Does the jellyfish gene glow in another living thing?)
*Question.* Is the gene of green fluorescent protein enough to make a cell glow, with nothing else from the jellyfish? And can it then show where a gene of the worm is at work?

*Method.* Douglas Prasher had cloned the gene and sent it. The graduate student Ghia Euskirchen copied only the letters that spell the protein, and put them in a ring in *Escherichia coli* behind a switch that a chemical turns on. Yuan Tu then put the gene behind the switch of *mec-7*, and the ring into worms. William Ward compared the light of the bacterial protein with that of the jellyfish [@chalfie1994; @chalfie2008nobel].

*Control.* Bacteria with the same ring and no jellyfish gene. For the worm: the cells that two other methods had already shown for *mec-7*, an antibody against its protein, and its switch joined to the enzyme that makes a blue dye.

*Result.* The bacteria with the gene glowed green, and the control bacteria did not. In young worms four touch cells shone most, a pair in the middle of the body and a pair in the tail, and often their long thin fibres too. A few other nerve cells gave weak to moderate light. The pattern was similar to that of the two older methods.

*Rules out.* That a special enzyme of the jellyfish is needed. Bacteria have none, and they glowed.

*Open.* The light tells when the switch is on, but not how much of the worm's own protein is there. Whether the borrowed stretch was the whole switch must be tested for each gene.
:::

There is a small lesson in the history. Other laboratories had received the same DNA and saw no light. They had cut the piece out with an enzyme, and so it still had some letters of the jellyfish outside the gene. Euskirchen's piece held the coding letters and nothing else, made with the polymerase chain reaction [@chalfie2008nobel]. How the ends were made decided whether anybody saw anything.

## Reading the picture

What would you want to see in a paper beside such a worm? @fig:f7-10-worm has the anatomy and three pictures.

::: figure fig:f7-10-worm {fig=f7-10-worm width=1 alt="Above, a worm from its left side with the head on the left. Six touch cells: ALM, a pair at the middle of the body, near the back; AVM, one cell in the front half, near the belly; PVM, one in the rear half, near the belly; PLM, a pair in the tail. A long fibre runs forward from each. Below, three dark pictures. Switch and GFP: the gut is dim and the touch cells shine. No GFP: the gut is dim and nothing else shows. GFP, no switch: the gut is dim and nothing else shows."}
Above, the six cells that feel a gentle touch. Two are pairs with one cell on each side, so you see four spots and not six. Below, the picture and two controls that a reader asks for. A drawing after the anatomy in published descriptions [@goodmansengupta2019; @katta2019]; the cells and fibres are drawn thicker than they are.
:::

Look at the first dark picture as if it stood in a paper, and ask four questions.

*What is measured?* Green light, at places in one animal, at one moment. It is not the protein of *mec-7*, and it is not the message of the gene.

*What must be assumed?* That the borrowed stretch holds the whole switch. That the green protein folds in each cell where it is made. That a dark cell is dark because the switch is off. And that the cell has the ring at all: worms can lose such rings from some of their cells, so a cell may be dark because it holds nothing.

*Which control catches a false glow?* The gut of a worm gives off light of its own, and some filters make it look green. So you need the same worm without the gene, in the same light and with the same exposure. That is the [[blank]] of this picture. And a ring with the green gene and no switch shows whether the ring lights up some cells without any help. In the text that we could read, the worms are compared with the two older methods. A worm without a switch is not described there, so this is the control that you would ask for.

*Which control catches a false darkness?* A known switch that is on in all cells, joined to the same green gene.

::: pitfall pit:f7-10-light-has-a-memory (The light has a memory)
The barrel needs time before it glows, and then it often lasts for many hours. So a cell can still glow long after the switch went off. A picture of a reporter shows the past hours and not the present minute.
:::

::: check chk:f7-10-what-glows
A reporter with the switch of *HSP104* and the green gene is put into yeast. After warmth the cells become three times brighter. What has been measured? What has not been measured about the protein Hsp104?
:::

::: check chk:f7-10-dark-cell
In a worm with a reporter one of the two ALM cells is dark and the other is bright. Give two explanations. How could you tell them apart by looking at twenty worms?
:::

---
title: When to look instead
---

Six flasks of baker's yeast. In this strain the protein Hsp104 carries a green fluorescent protein on its tail. Three flasks grow at 25 °C, and three were moved to 37 °C. Each gives a histogram, and each histogram has one peak.

This is the running case of the volume, with made-up numbers. The median light of the cells is 210, 190 and 230 in the cool cultures. In the warm ones it is 610, 680 and 630.

## Here the mean is honest

Look at @fig:f7-15-look-instead (a). The peak moves to the right as a whole. No dark group stays behind, and no second group appears. So the cells move together, and one number for a culture stands for a cell that you could find in it.

::: figure fig:f7-15-look-instead {fig=f7-15-look-instead width=1 alt="Two drawings. (a) Six histograms of green light, one for each culture. Three at 25 degrees peak at 210, 190 and 230, three at 37 degrees at 610, 680 and 630. Each has one peak. (b) Three yeast cells with the same light: spread evenly, gathered in the nucleus, and in six spots. Below them a histogram with one peak, and arrows lead from all three cells to the same place."}
Counting and looking. (a) The running case: six cultures, six single peaks. (b) Three cells that send out the same light. In the histogram they are one place, and under the microscope they are three. Made-up numbers and a drawing.
:::

::: example ex:f7-15-honest-mean (Is the honest mean a matter of luck?)
The mean of the three cool cultures is $(210 + 190 + 230)/3 = 210$, and that of the warm ones is $(610 + 680 + 630)/3 = 640$. The quotient is
$$ \frac{640}{210} = 3.0. $$
The blot of this volume gave 3.0 too, and the wells with an antibody 3.0.

Now picture another world. In it each cell has either 30 or 930 units. With @eq:f7-15-share a mean of 210 means that
$$ \frac{210 - 30}{930 - 30} = 0.20 $$
of the cells are bright, and a mean of 640 means 68 percent. A blot of broken cells would show the same threefold rise in both worlds. The histogram tells them apart, for the other world has two peaks and an empty place at 210 and at 640.
:::

What did we measure? Light, and not protein. To go from one to the other you assume three things. The tail does not change how much of the protein the cell makes and keeps. The tail glows in each copy; a new copy needs some time before it does. And the cell has little light of its own. The third is easy to test: take the strain without the green tail, at both temperatures. Suppose that it gives 30 units. Then the rise is $(640 - 30)/(210 - 30) = 3.4$, and not 3.0. A blot of both strains tests the first assumption.

Such strains exist. Two groups in San Francisco gave a green tail to one yeast protein after another, a strain for each [@huh2003]. With these strains more than 2,500 proteins were measured in single cells by flow cytometry [@newman2006].

How many measurements are there? Perhaps 10,000 cells in each flask, 60,000 in all. But the cells of one flask share their food, their warmth and their history. The question is about warmth, and warmth was given to flasks. So $n$ is three on each side. To treat the cells as 30,000 witnesses is [[pseudoreplication]], and it would make any small difference look certain.

## Same light, other place

Now look at @fig:f7-15-look-instead (b). In one cell the protein is spread out evenly. In the next it sits in the nucleus. In the third it is gathered in spots. All three send out the same light, so in the stream they are one dot three times over. The machine adds up the light of a cell while it flies by. It does not know where the light came from.

With Hsp104 this is no small matter. The protein works on others that have clumped together in the heat, and a group watched it at this work.

::: evidence ev:f7-15-spots (Where is Hsp104 after a heat shock?)
*Question.* What becomes of clumps of protein in yeast after a strong heat shock?

*Method.* Chuankai Zhou and co-workers looked at living yeast cells in which Hsp104 carried the green tail. They took pictures again and again, at several depths, while the cells recovered from 42 °C [@zhou2011hsp104].

*Control.* Cells without the shock hardly ever had spots. Pictures at several depths showed that a spot had not only moved out of focus. And in a strain with a changed Hsp104 that cannot do its work the spots stayed.

*Result.* After the shock there were bright spots. They walked about without a direction. Within about an hour and a half most of them grew weaker and were gone, while the light spread through the cell again.

*Rules out.* That the spots leave the cell or are only pushed aside. They end where they are.

*Open.* The total light of the cells is not reported. So we do not know from this paper what a histogram would have shown.
:::

There are three things that a stream of single cells cannot give. *Place*: where in the cell the light is. *Shape*: whether the cell has a bud, a spot, a long arm. *Time*: what the same cell does next, for a cell that has passed the beam is gone. For these you take pictures. Won-Ki Huh and co-workers looked at the green strains with a microscope and sorted three quarters of all yeast proteins into 22 kinds of place [@huh2003].

::: compare cmp:f7-15-count-or-look (Count in the stream, or look at a picture?)
| | Count in the stream | Look under the microscope |
| --- | --- | --- |
| Cells | ten thousand in a second | tens to thousands, depending on the machine |
| You learn | how much light in each cell | where the light is, and the shape of the cell |
| Time | many cells once | the same cell again and again |
| The decision that hides | the gate | which field you photograph, and what counts as a cell |
| The control | cells without the gene, one colour each | the same, and pictures taken blind |
:::

The microscope has a gate too, though nobody draws it. Somebody chose the field, and a program or a person decided where one cell ends. Volume F13 has chapters on both, on [[fluorescence-microscopy>]] and on [[image-segmentation>|finding cells in a picture]].

::: example ex:f7-15-rare-cell (One cell in a hundred)
Suppose that one cell in a hundred has turned on a gene. You look at 50 cells under the microscope. The chance that you see none of the bright ones is
$$ 0.99^{50} = 0.61. $$
In more than half of the cases you would write "no cell turns it on". In the stream, 10,000 cells hold about 100 bright ones. You see them if the line of the gate lets in far less than one percent of the dark.
:::

So the two ways need each other. When a paper has only one of them, ask what the other one would have shown.

::: check chk:f7-15-nucleus
After a treatment a protein moves from the cytosol into the nucleus, and its amount stays the same. What does the histogram show? What do you write if you have no pictures?
:::

::: check chk:f7-15-three-flasks
A legend says: "n = 30,000 cells, P < 0.0001". The cells came from one flask at each temperature. What is wrong, and what would you ask for?
:::

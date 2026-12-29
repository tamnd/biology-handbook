---
title: A blot from gel to picture
---

Think of a layer of jelly with a coin in the middle. You can see the coin, but you cannot touch it. A gel holds proteins in this way. They have been sorted by size, as Chapter 7, Gels, explains, and there they lie, inside. An antibody is a large molecule. It would need days to creep in, and days to be washed out again.

In 1979 Harry Towbin, Theophil Staehelin and Julian Gordon took the proteins out. They laid a thin sheet on the gel and pulled the proteins across with an electric field. All bands arrived on the sheet in their old order, now on the surface, where a hand can reach them [@towbin1979]. This is the reason for the whole method: *a sheet can be touched and a gel cannot*.

::: definition def:f7-13-western-blot (Western blot) {lean="none: a term of laboratory practice"}
In a **western blot** the proteins of a sample are sorted by size in a gel, brought onto a sheet, and made visible there with an antibody.
:::

## Step by step, with the reasons

@fig:f7-13-blot-strip follows one protein on its way. The numbers in the list are those of the panels.

::: mechanism mech:f7-13-from-gel-to-light (From gel to light)
1. In the [[gel-electrophoresis|gel]] the chains are unfolded and coated with soap, and small ones run ahead.
2. An electric field pulls them sideways onto a sheet that holds on to any protein.
3. The bare parts of the sheet are covered with a harmless protein, for example from milk. If they stayed bare, the sheet would catch the antibodies too, for they are proteins.
4. The first antibody is added. It stays where it finds its patch, and the rest is washed away.
5. The second antibody holds on to the legs of the first. It carries an enzyme.
6. The enzyme makes light, or a colour, from a substance in the liquid. A camera sees a band.

::: figure fig:f7-13-blot-strip {fig=f7-13-blot-strip width=1 alt="Six small panels. 1: a gel with bands. 2: arrows pull the bands onto a sheet. 3: milk protein fills the bare parts of the sheet. 4: a first antibody sits on X. 5: two second antibodies with enzymes sit on the first. 6: the enzymes give light and a camera sees one band."}
From gel to light. X is blue, all other proteins are grey, and the enzyme is orange. The molecules are not to scale.
:::
:::

Each step has its own fault. If the pull is too weak, large proteins stay in the gel. If it is too long, small ones run through the sheet and are lost. If the cover is poor, the whole sheet turns grey. And if the wash is too short, everything shines.

## Why two antibodies?

Why not fix the enzyme to the first antibody and save a step? There are two reasons.

::: example ex:f7-13-two-layers (What the second layer buys)
*Example with made-up numbers.* Four second antibodies find room on the legs and the back of one first antibody, and each carries 2 enzymes. So one molecule of X gets $4 \times 2 = 8$ enzymes in place of 2, and the band is four times as bright.
:::

The second reason is a practical one. A laboratory may own fifty first antibodies from rabbits. One bottle of a second antibody, made against rabbit antibodies, serves them all. So the enzyme has to be fixed to one kind of molecule only.

::: definition def:f7-13-secondary-antibody (Secondary antibody) {lean="none: a term of laboratory practice"}
A **secondary antibody** is an antibody that holds on to other antibodies, for example to all those from rabbits. It carries the enzyme or the dye.
:::

There is a price. The second layer multiplies each fault of the first. A first antibody on the wrong protein gets its four helpers as well.

## The running case

Now to our claim: in baker's yeast, protein X rises when the cells go from 25 °C to 37 °C. @fig:f7-13-cut-blot shows the blot with bottle B. Panel (a) is the whole sheet. The four lanes hold cool and warm cells of the normal strain, and cool and warm cells of the strain without the gene of X.

::: figure fig:f7-13-cut-blot {fig=f7-13-cut-blot width=1 alt="Panel a, the whole sheet: a ladder and four lanes. The band of X at 102 is weak in the cool and strong in the warm normal cells and is missing in the strain without the gene. A band at 60 is in all four lanes. Pgk1 is even. Panel b: two narrow strips cut from it, X at 102 and Pgk1. The band at 60 is gone."}
One blot, shown twice, as an example with made-up numbers. (a) The whole sheet with bottle B. (b) The same sheet, cut to two strips. Nothing in (b) is false, and yet something is missing.
:::

::: example ex:f7-13-read-the-sheet (Read the whole sheet)
*Example with made-up numbers,* in units of light:

| Band | normal, 25 °C | normal, 37 °C | no gene, 25 °C | no gene, 37 °C |
| --- | --- | --- | --- | --- |
| 102 kDa | 100 | 300 | 0 | 1 |
| 60 kDa | 200 | 200 | 200 | 200 |
| Pgk1 | 100 | 102 | 98 | 101 |

*First,* the band at 102 kDa. It has the right height and it is gone when the gene is gone. So it is X. Divided by Pgk1 it rises by $(300/102)/(100/100) = 2.94$, which fits the threefold rise of the three pairs of cultures in Chapter 2.

*Then* the band at 60 kDa. It stays when the gene is gone. So it cannot be made from this gene, neither whole nor in pieces. Bottle B holds on to a second protein.
:::

The claim about X survives. On a blot, bottle B can be used, because the gel has parted the two proteins, and you read at 102 kDa. What the reader must know is that the bottle sees two things.

## What the scissors take away

Panel (b) shows how such a blot often looks in print. Two narrow strips, tidy and dark, X above and Pgk1 below. The band at 60 kDa is gone, and with it the warning. A person who sees panel (b) will buy bottle B and use it for a stain, where no gel sorts the proteins. There the second protein will be taken for X.

It need not be bad will, for journals have little room. Many print the whole sheet in a file beside the paper. Look for it.

*What is measured?* Light at one height of the sheet. *What is assumed?* That X runs at this height, that it reached the sheet, that nothing else with a similar patch lies there, and that twice the protein gives twice the light. *How does it fail?* A wrong protein, a lost one, a grey sheet, a band too bright to grow. *What does a reader ask to see?* The whole sheet with its ladder, the lane without the gene, the loading control, and how many cultures there were.

::: check chk:f7-13-no-milk
Somebody forgets to cover the bare parts of the sheet. What will the picture look like? Would the strip with the second antibody only show the fault?
:::

::: check chk:f7-13-piece-of-x
In another blot a band at 60 kDa disappears in the strain without the gene, together with the one at 102 kDa. What could it be now? Is this antibody better or worse than bottle B?
:::

---
title: A sample that must say no
---

A dark stripe on a white sheet, and the paper under it says "protein X". How does the stripe know its name? It does not. Somebody added a molecule that is expected to hold on to protein X, and then something that makes this molecule visible. The stripe says that something held on to something.

This volume follows one claim through all its chapters: *in baker's yeast, protein X rises when the cells go from 25 °C to 37 °C*. Protein X is a real protein, Hsp104, with a mass of 102 kilodaltons (kDa). The bands and the numbers that you will see are an example with made-up numbers. The picture comes from a [[western-blot>]], which Chapter 13, Antibodies, explains. Here you need its layers.

## Two layers, two ways to be wrong

First the proteins of the cells are sorted by size and brought onto a sheet. Then an [[antibody>]] is added, a protein that holds on to one kind of target. It is the *first antibody*, and it should hold on to X. It gives no light. So a *second antibody* follows. It holds on to any first antibody, and it carries a small enzyme or a dye that can be seen. @fig:f7-02-three-nos shows the layers in panel (a).

*What is measured?* The light of the second antibody. *What is assumed?* A chain of two links: the first antibody sits on X, and the second antibody sits on the first. Each link can fail by itself, so each needs its own control.

::: mechanism mech:f7-02-from-light-to-name (From light to a name)
1. As planned, the first antibody holds on to X, the second holds on to the first, and its enzyme or dye gives light.
2. The second antibody can also stick to the sheet or to a protein of the sample. Then there is light with no first antibody under it.
3. The first antibody can also hold on to another protein Z that has a similar patch on its surface. The camera sees one stripe and cannot tell the three cases apart.

::: figure fig:f7-02-three-nos {fig=f7-02-three-nos width=1 alt="Three panels with proteins on a sheet. Panel a: a first antibody sits on protein X and a second one with a light sits on the first. Panel b: no first antibody, and a second antibody has stuck to another protein. Panel c: X is missing, and a first antibody with its second has stuck to protein Z."}
What each layer can do wrong. (a) The whole method. (b) Without the first antibody, whatever shines comes from the second. (c) Cells without the gene have no protein X, so whatever shines is something else. The molecules are not to scale.
:::
:::

## The strip with the second antibody only

Leave out the first antibody and do all the rest. Whatever is seen now comes from the second antibody, or from the sheet. If this strip is clean, the second antibody does not stick by itself, and the light in the other strips needs the first antibody.

People often want more from this strip than it can give. It says nothing about the first link. If the first antibody sits on the wrong protein, the strip without it is as clean as ever. The Histochemical Society, which wrote rules for such stains in tissue, calls it a serious error to take the clean strip as a sign that the first antibody is right [@hewitt2014].

## The strain without the gene

For the first link you need a sample that has everything except X. In yeast this can be had: a strain from which the [[gene>]] of X was taken out. Its cells have all other proteins. If the first antibody holds on to X only, the lane of this strain is empty at the place of X.

::: example ex:f7-02-lane-of-the-strain (Read the empty lane)
The example with made-up numbers has three cultures of each strain at each temperature. These are the bands at 102 kDa, in units in which the mean of the normal strain at 25 °C is about 100.

| Strain | 25 °C | 37 °C |
| --- | --- | --- |
| normal | 100, 84, 114 | 297, 289, 319 |
| without the gene of X | 0, 1, 0 | 1, 0, 2 |

Read the second row first. The largest number in it is 2, at 37 °C. The smallest band of the warm normal cells is 289. So at most $2/289 = 0.007$ of this band, less than one hundredth, can be something other than X.

Now ask what the row does not say. It speaks about the height of 102 kDa. A band at another height, or the same antibody in cells of a mouse, needs its own lane.
:::

This lane is the strongest "must say no" of the whole experiment, because only one thing is missing from it. It also has its own weak side. The missing gene can change the cells, and a protein Z could go away together with X. So the lane is read together with the size of the band and, best of all, with a second antibody against another patch of X. Chapter 12, Interfering, tells what can be done when a gene cannot be taken out.

## Untreated, or treated with nothing

One more sample must say "no", or rather "as before". It is the culture that stays at 25 °C. Without it, a strong band at 37 °C is a band and no rise. It is the [[control-group]] of Volume F4, and it catches this lie: *it was like that already*.

It has to share everything with the warm culture but the warmth. If the warm cells are moved into fresh medium and the cool ones are not, then two things differ. The best "untreated" culture is moved, shaken, spun and frozen like the other one, at 25 °C.

::: check chk:f7-02-which-strip
A blot shows a band at 60 kDa besides the one of X. The strip with the second antibody only is clean. The strain without the gene still has the band at 60 kDa. Which link in the chain is broken?
:::

::: check chk:f7-02-clean-strip-claim
A paper writes: "The antibody is specific for X, since no signal was seen when it was left out." What does the clean strip show, and which lane would you ask for?
:::

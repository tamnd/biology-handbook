---
title: The limit of the light microscope
---

Take a good laboratory microscope of today and put a drop on the slide that holds a million living *E. coli*. Focus, and look. At first you see an empty field, evenly bright. You turn the light down a little. Now thin grey outlines appear, some of them moving, as if someone had drawn rods on wet glass with a hard pencil. The cells were there the whole time.

Nothing is wrong with the lens. This answers your first prediction: the microscope is sharp enough, and still you see them badly. Two different things decide what a picture shows.

## Sharp enough, and still empty

The first is the [[resolution]], which you know from Volume C1. It is the smallest distance at which two points still look like two. For light it is about the wavelength divided by twice the numerical aperture, so for green light and the best common lenses it is near \qty{0.2}{\micro m} [@abbe1873]. More [[magnification]] does not help below that limit; it makes the same blur larger.

The best lens of van Leeuwenhoek could part two points \qty{1.35}{\micro m} from each other [@cocquyt2021]. A rod \qty{3}{\micro m} long is longer than that, so its shape can be seen. A modern [[light-microscope]] does more than six times better. So why is the field empty?

You see a dark letter on this page because the ink sends less light to your eye than the paper. Print the letter in white, and it is gone, however sharp your eyes are. This second thing is [[image-contrast>|contrast]]: the difference in brightness between a thing and its background. As a number, take the brightness $I_b$ of the background and $I_c$ of the cell:
$$ C = \frac{I_b - I_c}{I_b}. $$
In words: which part of the light of the background is missing where the cell is. A cell as bright as the background has $C = 0$. A cell that lets no light through has $C = 1$.

::: example ex:b1-01-two-contrasts (Two cells in numbers)
These numbers are made up. In a picture without dye the background has a brightness of 200 and a cell has 190. So
$$ C = \frac{200 - 190}{200} = 0.05. $$
After a dye the cell has a brightness of 40:
$$ C = \frac{200 - 40}{200} = 0.80. $$
Both pictures have the same resolution. The second has sixteen times the contrast, and only in the second would you count the cells with ease.
:::

## A cell that light can hardly tell from water

Why is a bacterium so clear? A leaf is green because its pigments swallow red and blue light. Most of the molecules in *E. coli* swallow no visible light at all: not the water, not the proteins, not the DNA. The light that enters the cell comes out again on the other side with nearly all its strength.

But one thing has changed. Light goes more slowly through matter than through empty space. The number that tells how much more slowly is the *refractive index* $n$. For water it is about 1.333. A bacterium is water with much protein and other matter in it, and the more of it, the higher the index.

::: example ex:b1-01-late-by-a-tenth (How late is the light behind a cell?)
In *E. coli* about \qty{300}{mg} of dry matter sit in each millilitre of the cell. Each gram in a millilitre raises the index by about 0.175 [@oldewurtel2021]. So the index of the cell is about
$$ n = 1.333 + 0.300 \times 0.175 = 1.386. $$
Two waves start together. One goes through \qty{1}{\micro m} of cell, the other through \qty{1}{\micro m} of water beside it. The first falls behind by the thickness times the difference of the two indices:
<!-- bhb:allow U003 s is a distance here, by which the light falls behind -->
$$ s = 0.053 \times \qty{1000}{nm} = \qty{53}{nm}. $$
Green light has a wavelength of \qty{550}{nm}. So the light behind the cell is late by $53/550 = 0.096$ of a wave, about a tenth.
:::

A tenth of a wave late, and as strong as before: that is the whole mark which a clear cell leaves on light. @fig:b1-01-phase-wave shows it. Your eye measures the strength of light. It cannot tell a wave that is late from one that is on time. So the information is in the light, and you are blind to it.

::: figure fig:b1-01-phase-wave {fig=b1-01-phase-wave width=1 alt="Two drawings. Drawing a: two waves run from left to right with the same height. The upper one goes through water only. The lower one goes through a grey block, a cell one micrometre thick, and comes out with the same height but a little behind: a short red bar marks the delay. Drawing b: two round fields with the same rod-shaped cell. In the upper field, bright field, only a faint outline shows. In the lower field, phase contrast, the cell is dark on a grey ground."}
A clear cell delays the light and does not weaken it. (a) Two waves of green light, one through water and one through a cell \qty{1}{\micro m} thick. Lengths along the way are true to scale. Behind the cell the wave has the same height and comes a tenth of a wave late. (b) The same cell in a plain microscope, called bright field, and with phase contrast. Drawings.
:::

## Turning a delay into a shadow

In the early 1930s Frits Zernike, a physicist in Groningen, found a way to make the delay visible. A lens gathers two kinds of light: the light that went straight through, and the small part that the cell bent aside. In the back of the lens these two pass at different places. Zernike put a thin ring there, on the place of the straight light. The ring shifts that light by a quarter of a wave and weakens it. When the two kinds meet again in the picture, they no longer add up to the same brightness: where a cell was, they work against each other, and the cell looks dark on grey. This is **phase contrast microscopy**. It needs no dye, so the cell lives on while you watch it.

::: definition def:b1-01-phase-contrast (Phase contrast microscopy) {lean="none: a definition of a method of observation, with no mathematical statement to check"}
**Phase contrast microscopy** is light microscopy with a ring in the lens that turns the small delay of light behind a clear object into a difference in brightness.
:::

Zernike showed it to the firm of Zeiss in Jena in 1932. He told later what a senior man there said: "If this had any practical value, we would ourselves have invented it long ago" [@zernike1955]. The Nobel Prize for physics came in 1953. Today nearly every laboratory that grows microbes has such a lens.

With it you see living bacteria swim, grow and divide. You even see that the inside is not all alike. The region with the DNA, the [[nucleoid>]], holds less protein and other matter than the rest, so it delays the light less and looks paler. This fits with measurements of the index of both parts [@valkenburg1984].

Phase contrast has its price too. A bright rim, the halo, runs round each cell and is no part of it. Thick things become a maze of light and dark. And the limit of \qty{0.2}{\micro m} has not moved at all, because the ring changes contrast and not resolution.

::: check chk:b1-01-white-on-white
Which of these changes helps with the resolution, which with the contrast, and which with neither: blue light in place of green, an eyepiece with twice the power, a dye, a ring for phase contrast?
:::

::: check chk:b1-01-same-index
Someone puts bacteria into a harmless syrup of protein with the refractive index 1.386. What will they see with phase contrast?
:::


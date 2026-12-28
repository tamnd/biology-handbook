---
title: The list that still grows
---

You stand at a hedge in flower and write down each species of insect. The first visitor is new. The tenth is a honey bee again. After an hour a wasp still turns up that you have not seen before. How many species *should* you have by now?

Begin with a simple hedge. Six kinds visit it, all equally often, and each visit comes by chance. This hedge is a die. The six faces are the kinds, and a throw is a visit.

::: example ex:l5-12-faces-of-a-die (How many faces in six throws?)
*One face, one throw.* The chance that a throw is not a four is $5 / 6 = 0.833$.

*One face, six throws.* All six throws must miss it, one after the other. Multiply six times: $(5 / 6)^6 = 0.335$. In about one of three trials the four does not come at all.

*All faces.* Each face is seen in the rest of the trials, $1 - 0.335 = 0.665$. On average you see $6 \times 0.665 = 3.99$ faces, and two are missing.

*Twelve throws.* $6 \times (1 - (5 / 6)^{12}) = 5.33$ faces. Twice the work gave a third more.
:::

Now say the same for any number of species. In words: find the chance that one find misses one species. Multiply it by itself, once for each find. What is left up to one is the chance that the species is on your list. Take it times the number of species. Write $S$ for the species that live there and $n$ for the animals that you have seen.

::: model mod:l5-12-equal-species (A list from equally common species) {lean="none: a mean of independent draws, worked out in words in the example before it"}
*Assumptions.*

1. There are $S$ species, and each is equally common.
2. Each find is one animal, and its species comes by chance.
3. One find does not change the next.
4. You name each animal correctly.

*Result.* After $n$ finds the expected number of species on the list is
$$ S \left( 1 - \left( 1 - \frac{1}{S} \right)^n \right) $$

*Where it fails.* Real species are not equally common, and animals and plants come in groups. Then the list grows more slowly than this.
:::

::: example ex:l5-12-fifty-kinds (Fifty species, twenty finds an hour)
A place has 50 equally common species, and you see 20 animals in an hour. The numbers are made up.

*First hour.* $50 \times (1 - (1 - 1 / 50)^{20}) = 16.6$ species.

*Second hour.* After 40 finds it is $50 \times (1 - (1 - 1 / 50)^{40}) = 27.7$, so $27.7 - 16.6 = 11.1$ are new.

*Compare.* The step shrinks, although nobody got tired.
:::

::: simulation sim:l5-12-effort (Two places with fifty kinds) {sim=effort}
Two places have 50 kinds each, and you see 20 animals in an hour. In the even place all kinds are equally common. In the uneven place the second kind is half as common as the first, the third a third as common, and so on. The program walks each place 2,000 times for 20 hours.

In the first three hours the even place gives 16.6, 11.1 and 7.4 new kinds, as the formula says. The uneven place gives 12.5, 7.1 and 5.1. To find 45 of the 50 kinds takes 114 sightings in the even place and 291 in the uneven one.

*What it leaves out.* Clumps, seasons and mistakes in the names.
:::

So with 12 species in the first hour, expect fewer new ones in the second. How many depends on how many live there.

## The forest again

The forest plot of Barro Colorado Island has 225 species among its trees at least 10 cm thick. We computed the mean number of species in one hectare, in two, and so on up to 50. @fig:l5-12-species-effort has both curves.

::: figure fig:l5-12-species-effort {fig=l5-12-species-effort width=1 alt="Species found, from 0 to 250, against hectares searched, from 0 to 50. A dashed curve, equally common species, stands at 192 at one hectare and reaches its limit of 225 before five. A solid curve, the forest, stands at 91 at one hectare, 159 at five, 183 at ten and 208 at 25, and reaches 225 only at 50."}
The solid curve is the forest, computed from the table of [@condit2002]. The dashed curve is the formula for 225 equally common species with the same number of trees.
:::

At one hectare, with 429 trees on average, the formula expects 192 species, and the forest has 91. Two things hold the real curve down.

*Some species are common, and many are rare.* The five commonest species have 28 of 100 trees, while 19 species have a single tree in the whole plot. Common ones fill your list with repeats. Even 429 single trees, drawn by chance from all 50 hectares, have only about 104 species.

*Neighbours are alike.* Trees of one species stand together. So 429 trees from one hectare have only 91 species, 13 fewer than 429 trees from everywhere. The clumps that spoiled your count of *Gustavia* also slow down your list.

So expect a real list to grow more slowly than the formula, and for longer.

## How to compare two lists

1. *Compare at the same effort.* Cut the longer list back to the time, the area or the number of animals of the shorter one. Volume L2 does this by calculation and calls it [[rarefaction>]].
2. *Look at the end of the curve.* If the last hour brought many new names, the list says "at least".
3. *Use the species that you saw once.* With the rule of Anne Chao, from the last chapter of Volume A1, they give a lower limit for the species that you have missed.

One limit stays: ten mornings of watching birds do not show the owl.

## Ten minutes

Throw a die six times and count the different faces. Do this ten times, and take the mean. The rule says 3.99, and your mean will mostly lie between 3.5 and 4.5. Then call the faces 1 to 3 "sparrow", 4 and 5 "pigeon", and 6 "kingfisher", and count the species in three throws. Which one do you mostly miss?

::: check chk:l5-12-new-in-the-last-hour
Two people list the plants of two railway yards, one each. After three hours the first has 60 species, and the last hour gave 12 new ones. The second has 52, and the last hour gave one. Which yard has more species? What would you do next?
:::

::: check chk:l5-12-ten-kinds
A pond has ten equally common species of water insects. How many do you expect after ten finds? Use $(0.9)^{10} = 0.349$.
:::

The same questions come back at each size of life.

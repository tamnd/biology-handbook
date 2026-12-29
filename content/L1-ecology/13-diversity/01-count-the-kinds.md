---
title: Count the kinds
---

Two ponds lie side by side near the village of Chapter 1. This is an example with made-up numbers. In each pond you find 100 rooted plants of four kinds. In the clear pond there are 25 of each kind. In the other pond 97 are cattails, and the last three plants are one lily, one sedge and one water fern. Which pond is more diverse?

If you count kinds, the ponds are equal: four and four. This count has a name.

::: definition def:l1-13-species-richness (Species richness) {lean="none: a definition of life science; the formal content is the size of a finite set"}
The **species richness** $S$ of a place or a sample is the number of species in it. It has no unit. Always say which organisms you counted, in which area, and how many individuals you looked at.
:::

But walk along the bank and look at ten plants picked by lot. In the clear pond you will nearly always see three or four kinds. In the other pond you will see ten cattails in about 73 of 100 tries. The number of kinds that you see depends on how evenly the individuals are shared out, and on how many you look at. Volume L2 has two tools for this. A [[diversity-index>]] puts richness and evenness into one number, and [[rarefaction>]] compares samples of different size fairly.

This chapter stays with $S$, because everybody can count kinds.

## Half of the forest is fifteen species

Back to the island, which is called Barro Colorado. In 1982 the plot held 21,457 trees thicker than 10 cm, of 225 species [@condit2002]. If each species had the same share, each would have about 95 trees. @fig:l1-13-common-rare shows the true shares.

::: figure fig:l1-13-common-rare {fig=l1-13-common-rare width=1 alt="A graph with 225 thin bars, one for each species, in the order from the most common to the rarest. The number of trees goes from 0 to 1,800. The first two bars reach about 1,700, and the bars fall fast. The first 15 bars are dark red, with the words 15 species, half of all trees. The other 210 bars are grey and soon too low to see, with the words 210 species, the other half."}
The 225 species of trees thicker than 10 cm in the plot on Barro Colorado in 1982, one bar each. The bars are counts from the open data of the census [@condit2002].
:::

The commonest tree, *Faramea occidentalis*, has 1,717 trunks, and *Trichilia tuberculata* has 1,681. Fifteen species hold half of all the trees. At the other end 66 species have fewer than ten trees each, and 19 have one. The species in the middle of the list has 25 trees, about one for every two hectares.

::: example ex:l1-13-mean-and-middle (The mean and the middle)
The mean number of trees for each species is $21457 / 225 = 95.4$. The median is 25. A mean so far above the median says that a few large numbers pull it up. The fifteen commonest species have 10,781 trees together, and $10781 / 21457 = 0.502$, one half.

A limit to check: if all species were equally common, the mean and the median would be the same number.
:::

This pattern is not a quirk of one island. Take any list of many species with their counts, from moths at a lamp to birds in a town. You will nearly always find a few common ones and a long tail of rare ones.

So the question of this chapter has a sharper form. It is not hard to see how fifteen common trees fill a forest. The riddle is the long tail. A species with ten trees in 50 hectares can lose them all in a few storms. Why are there still so many of these species?

## A ledger of kinds

Chapter 6, Numbers that grow, kept a ledger of a population with four doors. We can keep one for species too:

$$ \text{species later} = \text{species now} + \text{species that come} - \text{species that are lost} $$ {#eq:l1-13-ledger}

A species comes when its first seedling grows from a seed blown or carried in from outside. Over long times species also come because old species split into new ones, as Volume E1 explains. A species is lost from the plot when its last tree there dies. It may still live next door, so this is a loss from the plot and not from the Earth.

Each explanation in this chapter must do its work through one of these two doors. When somebody tells you why a place is rich, ask which door they mean.

::: check chk:l1-13-two-ponds
A friend samples ten plants from each pond of the example and reports: "The clear pond has four species and the green pond one. The clear pond is four times as rich." What is true in this report, and what is wrong with it?
:::

::: check chk:l1-13-which-count
The same plot has 225 species in this section and 299 in the opening of the chapter. Name the reason.
:::

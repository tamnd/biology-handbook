---
title: A hundred and seven bottles
---

Each morning a biologist lifts a glass bottle to the light. Some of the fruit flies in it, *Drosophila melanogaster*, have orange eyes and some have white ones. In the bottle beside it all flies have white eyes, and in the next one all have orange eyes. Every bottle began in the same way. The flies got the same food, stood at the same temperature and came from the same stock. What made the bottles so different?

The biologist was Peter Buri, and he set up the bottles for exactly this question. He reported the result in 1956 [@buri1956].

## A gene that you can see

Buri needed a gene whose copies he could count without any instrument. He chose the gene *bw*, short for *brown*, which has to do with the colour of the eye. He used two of its alleles, *bw* and bw75, in flies that also had another mutation, so that the colours came out clear. A fly with two copies of bw75 had bright red-orange eyes. A fly with two copies of *bw* had white eyes. A fly with one copy of each had light orange eyes [@buri1956].

We call bw75 the orange allele and *bw* the white allele. The middle colour is the useful part. It shows the [[heterozygous]] flies, so a look at the eyes tells you both copies of the gene in each fly. Sixteen flies have 32 copies, and Buri could count every one of them with his eyes.

## The design

Buri put 16 flies into each of 107 bottles, 8 females and 8 males. Every fly had one orange and one white allele. So each bottle started with 16 orange copies among 32, a share of exactly one half. The flies mated and laid eggs. From the young flies of each bottle he took 8 females and 8 males, without choosing them by their eyes, and put them into a new bottle. He noted their eye colours. This was one generation. He went on for 19 generations [@buri1956].

Compare this with the cup. The 32 copies in a bottle are the beads. A new bottle of 16 flies is one round of draws. There are 107 cups, all with the same start and with the same rules.

::: evidence ev:e1-07-buri (Can chance change a population when no variant is better?)
*Question.* Do small populations with the same start drift apart, and does the mean of all of them stay where it was?

*Method.* 107 bottles, each with 16 parents in every generation and 16 copies of each allele at the start. The eyes of the flies show the copies, which were counted for 19 generations [@buri1956].

*Control.* All bottles had the same food, a temperature of 25 °C and the same stock of flies, so a steady push would move them all in the same direction. The other 106 bottles are the comparison for each bottle. In separate tests, with larger populations in cages among them, Buri looked for an advantage of one allele.

*Result.* The bottles spread out. After 19 generations 30 bottles had only the white allele, 28 had only the orange one, and 49 still had both. The mean share of the orange allele over all bottles was 0.500 at the start and 0.472 at the end. In between it stayed from 0.469 to 0.506.

*Rules out.* It rules out selection as the main cause. Selection for one allele would have filled the bottles of one kind and left the other kind almost empty. It also rules out different surroundings, because all bottles had the same. The spread comes from which flies happened to be parents.

*Open.* The mean at the end lies a little below one half, and a small effect of the alleles on the flies cannot be excluded. In a second series of 105 bottles, 13 lost the orange allele and 30 lost the white one. There the orange allele rose in the first four generations, and Buri thought it doubtful that this rise meant anything.
:::

## Read the picture

@fig:e1-07-buri-bottles shows the bottles at three times. Read it in this order.

*The axes.* Along the bottom is the number of orange copies in a bottle, from 0 to 32. The height of a bar is the number of bottles with that count. All bottles together make 107 in each graph.

*Generation 1.* The bottles form one hill around 16. No bottle is far away: the lowest has 7 orange copies and the highest 22. One round of draws gives a small step.

*Generation 10.* The hill has fallen flat. There are bottles with almost every count. Two bars have begun to grow at the ends, for bottles that have only one allele left.

*Generation 19.* The ends now hold more than half of the bottles. In the middle about 49 are left, spread thinly.

*What stays.* Look for the balance point of each graph, where it would rest on a finger. It stays near 16. That is @prop:e1-07-mean-share-stays, seen in flies.

::: figure fig:e1-07-buri-bottles {fig=e1-07-buri-bottles width=0.95 alt="Three histograms, one above the other, on the same axis: the number of orange copies in a bottle from 0 to 32. The height is the number of bottles. In generation 1 there is one hill from 7 to 22 with its top at 16. In generation 10 low bars spread over all counts, and the bars at 0 and at 32 have grown to 7 and 8. In generation 19 the bar at 0 is 30 and the bar at 32 is 28, with low bars of 5 or fewer between them."}
The first series of Peter Buri, 107 bottles, drawn from the numbers in his Table 13 [@buri1956]. The end bars count all bottles that have only one allele. The hill of generation 1 becomes flat, and then the ends fill up. The mean of all bottles stays near 16.
:::

Why do the ends fill up? A bottle with 0 orange copies has no orange allele to draw, so its next generation has 0 as well, and so on for ever. The same holds for a bottle with 32. All other bottles go on moving. The ends work like the floor of a room in which you throw balls: a ball can bounce for a long time, but once it lies still it stays there. With no mutation and no visitor from another bottle, a lost allele does not come back.

::: example ex:e1-07-buri-table (From counts to a statement)
How far had the bottles gone after 19 generations?

*Fixed bottles.* $30 + 28 = 58$ of 107 bottles had one allele only. That is $58/107 = 0.54$, or a little more than half.

*Balance.* If neither allele is better, each of the 58 bottles is equally likely to end orange or white, like a toss of a coin. You expect 29 of each. The counts were 28 and 30, as close as one could wish.

*A doubt.* The second series gave 30 and 13 from 43 bottles. For a fair coin the expected number is 21.5, and a split as uneven as this comes up by chance in about 1 of 70 such series. So the second series asks for care. One series that fits this well does not settle that the two alleles are equal in every way.
:::

That answers the first question of your prediction, for these flies: about half of the bottles had only one kind.

## One bottle tells you nothing

Suppose that Buri had kept a single bottle, and that it was one of the 28. You would see white eyes disappear, slowly, over some generations. Perhaps white-eyed flies see badly? You could tell a good story, and it would be wrong. The other bottles show it, because in 30 of them the same alleles went the other way.

This is the lesson to take from the bottles to the field. A population in the wild is one bottle. When a variant becomes common there, chance is one of the possible causes, beside selection. To tell the two apart you need more than the rise itself: many populations, a measured fitness, or a pattern over many genes. Chapter 8 takes up such tests.

::: check chk:e1-07-if-selection
Suppose that the orange allele had been better by a clear amount. Draw or describe the histogram that you would expect for generation 19. Which two features would differ from the third graph of @fig:e1-07-buri-bottles?
:::

::: check chk:e1-07-why-many
Why did Buri use 107 bottles with 16 flies, and not one large cage with 1,712 flies? What would the large cage have shown after 19 generations?
:::

::: check chk:e1-07-never-back
In one bottle the count goes from 3 orange copies to 0. In the next generation, can it go back to 3? Name two events of real nature that could bring the allele back.
:::

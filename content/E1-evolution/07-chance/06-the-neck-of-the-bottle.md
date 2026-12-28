---
title: The neck of the bottle
---

A northern elephant seal is large, fat and slow on land. On a beach it was easy to kill, and its fat gave oil. From about 1810 to 1860 hunters took the seals along the coast of California and Mexico until almost none were left. By the 1890s the species was thought to be lost [@hoffman2024]. But on Guadalupe, an island far off the coast of Mexico, a few animals still came ashore.

How few? No one counted them all, because the seals spend most of their lives at sea. Different ways to estimate the smallest number give different answers.

| Source | Way to estimate | Smallest number |
| --- | --- | --- |
| Hoelzel and others, 2024 [@hoelzel2024] | history of the hunt, in 1892 | about 20 animals |
| Hoelzel and others, 1993 [@hoelzel1993] | models of the genes that are left | fewer than 30 for 20 years, or fewer than 20 for one year |
| An older estimate, repeated by Hoffman and others [@hoffman2024] | history, about 1890 | 20 to 100 animals |

So the honest answer is a range: between about 20 and 100 animals, and perhaps fewer for a short time. By 1922 there were about 350, and the law began to protect them. By 2010 there were about 225,000 [@hoffman2024]. From almost nothing to a crowd took a little more than a century.

::: definition def:e1-07-population-bottleneck (Population bottleneck) {lean="none: a term of biology, not a statement of mathematics"}
A **population bottleneck** is a time in which a whole population becomes small and then grows again. All later members descend from the few that lived through it.
:::

The lower row of @fig:e1-07-founders-and-neck gives the picture behind the word. Tip a bottle with beads of many colours. Only a few come through the neck, and they decide which colours are in the glass. Compare the two rows. Founders leave a large population that goes on without them. In a bottleneck there is no large population any more. The arithmetic of the sample is the same.

## What the neck lets through

How can a species come back without its variety? Follow it step by step.

1. *Before.* The population is large. Many variants are present, and most of them are rare.
2. *The fall.* Hunters, a storm or a disease kill most animals. If the cause does not ask for the variants, the survivors are a random sample. Most rare variants are lost here, all at once.
3. *The neck.* As long as the population is small, each generation is a small sample again. Chance has large steps, and more variants are lost or fixed.
4. *The return.* The numbers grow fast. Growth makes more copies of the variants that are left. It does not make new ones.
5. *Long after.* Only [[mutation>]] brings new variants, a few in each generation. This takes many thousands of generations.

Which step costs the most variety? Try the numbers.

::: example ex:e1-07-one-generation-neck (One generation or many?)
Twenty seals have $N = 40$ copies of each gene.

*One generation in the neck.* The factor is $1 - 1/40 = 0.975$. Only 2.5 percent of the expected variety is lost.

*Twenty generations in the neck.* The factor is $0.975^{20} = 0.60$. Now 40 percent is lost.

*Rare variants.* A variant with a share of 0.01 is missing from 40 copies with a chance of $0.99^{40} = 0.67$. Two of three such variants are lost in the first step.
:::

This answers the third question of your prediction, and it surprises most people: one generation with 20 animals takes almost none of the variety that two random copies show. It takes the rare variants. To lose most of the variety a population must stay small for a long time, or it must behave as if it were much smaller than it looks.

## What is left in the seals

Now to the measurements, which @fig:e1-07-seals brings together. The first came in 1974, when 21 proteins showed no difference between seals of five breeding places [@bonnell1974]. The simplest reading was a bottleneck, but proteins see only a small part of the genes. Today whole genomes can be read.

::: evidence ev:e1-07-seal-variety (Did the hunt take the variety of the seals?)
*Question.* Do the northern elephant seals of today have less variety than one should expect, and did they lose it in the time of the hunt?

*Method.* Read the genomes of living seals. In each animal count the places at which its two copies of the DNA differ. Do the same with DNA from bones and teeth in museums, from animals that died before or shortly after 1892 [@hoelzel2024].

*Control.* Nobody can repeat the hunt, so there is no true control. Two comparisons take its place. One is the same species before the hunt. The other is the closest relative, the southern elephant seal, *Mirounga leonina*. It never fell to such a small number [@hoelzel1993; @hoelzel2024].

*Result.* In living northern seals the two copies differ at about 1.8 of 10,000 places. In the southern species it is 14.9 of 10,000, about eight times as many [@hoffman2024]. In five old northern genomes the mean was 14.2, with a wide spread between the animals (a standard deviation of 9.2) [@hoelzel2024]. The part of the DNA that passes only from the mother, in the mitochondria, tells the same story. The northern species has two types and the southern one has 23 [@hoelzel1993]. Five northern seals from before the bottleneck had four types between them [@weber2000].

*Rules out.* It rules out the idea that elephant seals as a group have always had little variety. It makes it unlikely that the northern species was always poor in variants.

*Open.* There are only five old genomes, and their DNA is damaged, which can add false differences. How much of the loss came before, during and after the smallest number is still being worked out.
:::

::: figure fig:e1-07-seals {fig=e1-07-seals width=1 alt="Two graphs. Graph a: the number of northern elephant seals against the year, from 1880 to 2010, on an axis in powers of ten. A vertical bar at about 1890 spans 20 to 100. Points stand at 350 in 1922 and at 225,000 in 2010, and a dashed line joins them. Graph b: bars for the number of places in each 10,000 at which the two copies of the DNA of an animal differ. Northern, old: 14.2 with a long error bar from 5.0 to 23.4. Northern, today: 1.8. Southern, today: 14.9."}
The numbers came back and the variety did not. (a) Estimates of the number of northern elephant seals [@hoffman2024]. Each step up the axis is ten times more. The dashed line only joins the points. (b) Differences between the two copies of the DNA in one animal, for each 10,000 places. The line on the first bar shows one standard deviation up and down, from five old genomes [@hoelzel2024]. The bars of today are from living northern seals and from southern seals [@hoffman2024].
:::

The two graphs belong together. In (a) the population goes up by a factor of thousands. In (b) the bar for today is low. If you only counted heads, you would call the rescue complete.

## A population can be smaller than it looks

One thing does not fit yet. Twenty animals in one generation should lose 2.5 percent, and the seals lost about seven eighths. Time in the neck explains a part of it. Another part has to do with who has young.

Picture a beach with one large male that keeps the others away from 20 females. Twenty-one animals take part, but every pup has the same father. Half of all gene copies in the pups come from this one male, so chance has only his two copies to choose from on that side. Such a group loses variety like a much smaller one. Elephant seals live like this to a high degree: the males fight for the females, and few of them win [@hoelzel2024].

The same thing explains the flies in the bottles, in a milder form. Some of the 16 flies left many young and some left none. Buri worked out that his bottles lost variety like ideal populations of about 9 flies in the first series and about 11.5 in the second [@buri1956]. With 9 flies, or 18 copies, the rule leaves a variety of $0.5 \times (1 - 1/18)^{19} = 0.17$ after 19 generations. This is close to the 0.16 of the bottles.

This number has a name, the [[effective-population-size>]]. In plain words: how large would a population of the bead kind be, if it lost variety as fast as this real one? The effective size is usually smaller than the number that you count. It goes down when few males breed, when some parents have many more young than others, and when the population was small in some past generation. Volume E2 has the formulas.

For the seals, a study of the genomes put the effective size in the bottleneck at about 6 animals, with an interval from 5.0 to 7.5 [@hoffman2024]. That is less than the lowest count, as it should be. The exercises let you test whether this value explains all of the loss.

## Does it matter?

Do the seals suffer? They have grown to a large population, so the lack of variety has not stopped them. One team studied 219 seals that had been brought to a rescue centre, and found no link between inbreeding and body mass, fat or disease [@hoffman2024]. Another team found signs that the most inbred seals leave fewer young [@hoelzel2024]. The larger worry is about the future. A new disease meets a population of 200,000 animals that are nearly alike. Whether that will do harm, nobody knows today.

::: check chk:e1-07-founder-or-neck
Is each case a founder effect or a bottleneck?

1. Ten deer are released in a country without deer.
2. A hunted whale falls to a few hundred animals and recovers.
3. A frost kills all but 30 trees of a kind.
4. Two finches are blown to a new island.
:::

::: check chk:e1-07-growth-no-variety
A newspaper writes, "The seals are back to 200,000, so their genetic variety has been restored." What is wrong with the sentence? Which part of @fig:e1-07-seals do you show the writer?
:::

::: check chk:e1-07-smaller-than-it-looks
Two herds have 40 breeding cattle each. In the first there are 20 bulls and 20 cows. In the second there are 2 bulls and 38 cows. Which herd loses variety faster, and why?
:::

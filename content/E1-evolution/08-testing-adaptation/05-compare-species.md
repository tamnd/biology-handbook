---
title: Compare species
---

The black-legged kittiwake (*Rissa tridactyla*) is a gull too. It nests on ledges of steep cliffs above the sea, on a shelf hardly wider than the bird. Esther Cullen watched kittiwakes for years and found that they never carry an empty shell away. The shells stay in the nest, sometimes for weeks [@cullen1957].

On a narrow ledge no fox and hardly any crow can reach the nest, and white droppings around the ledge show it from afar. The brood is not hidden, so a shell gives nothing away. Yet the chicks of a kittiwake can be cut by a sharp edge, and they stay in the nest longer than other young gulls. If the habit were about cuts, germs or room in the nest, the kittiwake should have it more than any other gull. It does not [@tinbergen1962].

## Nature has done the experiment, more or less

You cannot make a gull live on a cliff for a million years. But some gulls did. So you look for species that live under different conditions and ask whether the trait goes with the condition.

::: definition def:e1-08-comparative-method (Comparative method) {lean="none: a definition in words; no formal statement is made"}
The **comparative method** tests a claim about adaptation by comparing species. It asks whether a trait arises again and again under the condition that the claim names, and it counts the separate origins of the trait, not the species.
:::

To see why the second half of the definition is there, count something.

## Ten species, two data points

Here is an example with made-up numbers. You study ten species of beetle. You think that dark beetles are favoured in wet forest. For each species you write down the rain of its forest and the darkness of its shell on a scale from 0 to 10. The result is in the left panel of @fig:e1-08-two-groups. Every beetle of wet forest is dark, and every beetle of dry forest is pale.

::: figure fig:e1-08-two-groups {fig=e1-08-two-groups width=1 alt="Two panels with made-up numbers. Left panel: a scatter plot of ten species of beetle, rain in metres a year from 0 to 3 across, and darkness of the shell from 0 to 10 up. Five open dots lie together at low rain and low darkness, and five filled dots lie together at high rain and high darkness. Within each cluster there is no slope. Right panel: the tree of the same ten species. It splits near the root into two bundles, one with five open dots and one with five filled dots. A single mark on the line that leads to the filled bundle reads dark shell arose once here."}
Ten species of beetle with made-up numbers. (a) Drawn as ten separate points, the species suggest a firm rule. (b) Their tree shows two groups. The dark shell arose once, on one line, and five species inherited it. There is one event to explain, not ten.
:::

Now look at the right panel, which shows how the ten species are related. The five dark species come from one ancestor that lived in wet forest. The five pale ones come from another. The dark shell arose once, and the five daughter species inherited it.

So how often did the thing happen that you want to explain? Once. One lineage got a dark shell and it lived in wet forest.

You know this fault as pseudoreplication: one mouse measured ten times is not ten mice. Here one event is measured in several daughter species. Joseph Felsenstein showed in 1985 how serious this is for comparisons between species, and gave a method to repair it [@felsenstein1985]. The method uses the *differences* between neighbours on the tree, because each split gives one new and separate comparison.

::: example ex:e1-08-count-origins (How much is one origin worth?)
Take the made-up beetles again. Suppose that half of all lineages live in wet forest, and that dark shells arise by pure luck, with no link to rain.

*One origin.* The chance that the one dark lineage happens to live in wet forest is

$$ \frac{1}{2} = 0.5. $$

That is almost no evidence, however many daughter species the lineage has.

*Five origins.* Now suppose that the tree is different. Dark shells arose five separate times, and each time in wet forest. If luck were the only cause, the chance of this is

$$ \frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} = \frac{1}{32} \approx 0.03. $$

*Compare.* Both cases can show the same number of dark species. The first is worth one toss of a coin, and the second five.
:::

## Four islands, four answers

The best comparisons are those where a trait arose many times, as in the lizards called anoles. The large islands of the Caribbean Sea, Cuba, Hispaniola, Jamaica and Puerto Rico, each have several species. On each island you find a similar set of body forms. Some species, such as the brown anole of Cuba (*Anolis sagrei*), sit low on wide trunks and have long legs. Others live on thin twigs and have short legs, or high in the crown and have large toe pads.

::: evidence ev:e1-08-anoles (Did similar anoles arise once or four times?)
*Question.* Do the long-legged lizards of the four islands come from one long-legged ancestor that spread, or did each island give rise to its own?

*Method.* Jonathan Losos and his co-workers built a tree of anoles from their DNA and marked the body form of each species on it.

*Control.* The two histories predict different trees. If one ancestor spread, then all lizards of one form should be close relatives, whatever their island. If each island has its own history, then the different forms of *one island* should be close relatives.

*Result.* The forms on the four islands arose separately, for the most part, so lizards with the same form on two islands are usually not close relatives [@losos1998].

*Rules out.* One origin that spread to four islands cannot explain the set.

*Open.* The tree shows that form goes with place again and again. It does not show how a long leg helps on a trunk. For that you need to watch lizards run.
:::

## What a comparison cannot do

A comparison is no experiment. Kittiwakes differ from black-headed gulls in many things, not only in the danger to the nest. Statisticians call such a hidden third thing a [[confounder>]]. Many separate origins make a confounder less likely, because it would have to be present each time. They never remove it.

So the two tools need each other. An experiment changes one thing and shows an effect now. A comparison covers long times and many lineages, and changes many things at once. When both point the same way, a claim stands much better than with either one.

::: check chk:e1-08-count-the-events
In a family of 40 flower species, 25 have long red flowers and are visited by hummingbirds. The tree shows that the long red flower arose three times. How many separate pieces of evidence do the 25 species give you?
:::

::: check chk:e1-08-kittiwake-rival
The kittiwake leaves its shells in the nest. Name one rival explanation for this difference between the two gulls that has nothing to do with predators. What comparison would test it?
:::

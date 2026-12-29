---
title: The globins draw their tree
---

Here are four globin chains of people and six numbers. Each number says at how many of 100 places two chains differ.

| | zeta | beta | delta |
| --- | --- | --- | --- |
| alpha | 40 | 55 | 54 |
| zeta | | 63 | 61 |
| beta | | | 7 |

You can draw a family tree from them with a pencil. The rule is: the fewer differences, the later the parting.

::: example ex:m1-16-join-nearest (From six numbers to a tree)
Take the smallest number. Beta and delta differ at 7 of 100 places, so they parted last. Join them with a short fork. The next smallest number is 40, between alpha and zeta. Join these two with a longer fork. Now two pairs are left. Between a member of one pair and a member of the other you read 55, 54, 63 and 61, a mean of 58. So the fork that joins the two pairs lies furthest back. The tree is finished: ((alpha, zeta), (beta, delta)).
:::

A program does the same with more care. It corrects each number for places that changed twice. And it allows each line its own speed. The method used here is called neighbour joining [@saitou1987]. @fig:m1-16-globin-tree shows the result for seven of your chains.

::: figure fig:m1-16-globin-tree {fig=m1-16-globin-tree width=1 alt="A tree that lies on its side, with its root at the left and seven tips at the right. The first fork parts myoglobin from all others. The next fork parts alpha and zeta from the beta group. In the beta group one fork joins gamma 1 and epsilon, and another joins beta and delta. Numbers stand at the forks: 91 at alpha and zeta, 100 at the beta group, 93 at gamma 1 and epsilon, 98 at beta and delta. A bar shows the length for 0.2 changes in each place."}
A tree of seven human globin chains. The length of a line from left to right is the number of changes for each place. Computed from the sequences of UniProt [@uniprotm1ch16].
:::

::: tree tree:m1-16-globins (Seven globins of one person) {data=globins fig=fig:m1-16-globin-tree}
Source: seven human sequences of UniProt [@uniprotm1ch16], at the 138 places that all of them share. Method: neighbour joining [@saitou1987], with the root placed at myoglobin. The support of each branch is on the figure, in per cent of 1,000 repeats [@felsenstein1985bootstrap]. The first fork parts myoglobin from the chains of the blood. The second parts the alpha kind from the beta kind.
:::

How sure is such a tree? Joseph Felsenstein found a simple test in 1985 [@felsenstein1985bootstrap]. Draw 138 places at random from the 138 of the alignment, with each place allowed to come up more than once. Build the tree again from this draw. Do it 1,000 times, and count how often a fork comes back. Beta and delta stood together in 98 percent of the repeats. That fork does not hang on a few lucky places. The test cannot find a fault that all places share, so 98 percent is not the chance that the fork is true.

## Ask a carp

The tree says that alpha and beta parted long ago. How long? Ask an animal whose line left ours early. The carp, *Cyprinus carpio*, has alpha and beta chains as well. The last common ancestor of carp and people lived about 435 million years ago [@kumar2022].

Perhaps the gene was copied after the two lines parted, once in each. Then your alpha would be closest to your own beta. Or the copying came first. Then your alpha would be closer to the alpha of the carp.

Compare. Your alpha agrees with the alpha of the carp at 70 of 141 places, or 50 percent. It agrees with your own beta at 62 of 139, or 45 percent. The same holds on the other side. Your beta agrees with the beta of the carp at 55 percent. And the two chains inside the carp agree at only 37 percent. Your alpha chain is nearer to a chain in a pond than to its partner in the same red cell.

So the copying came before the lines of carp and people parted. Is there a limit further back? The lamprey, a fish without a jaw, has no such pair. Its haemoglobin comes from another branch of the family [@hoffmann2010].

## A clock that ticks unevenly

Can one put a date on the fork? Count the differences between the human alpha chain and that of animals whose lines left ours at a known time. Horse: 17 of 141. Chicken: 42. Carp: 71. @fig:m1-16-clock shows it.

But differences are not changes. When a place changes twice, you see one difference, or none if the first letter comes back. So the count falls more and more behind.

::: model mod:m1-16-clock (Changes that come by chance at an even rate) {lean="none: a model of change in sequences, not a statement of mathematics"}
Each place of the chain changes by chance, at the same mean rate in each place and in each line. Let $d$ be the mean number of changes for each place since two chains parted. The share of places that never changed is then $e^{-d}$. If $p$ is the share of places that differ, and a place that changed is taken as different, then
$$ d = -\ln(1 - p). $$
If the rate is even, $d = k\,t$, where $t$ is the time since the parting. The model fails when some places may change freely and others hardly at all, and when a line speeds up or slows down. Both are the case in globins, so the result is a rough one.
:::

::: figure fig:m1-16-clock {fig=m1-16-clock width=1 alt="A plot. The horizontal axis is the time since the last common ancestor in million years, from 0 to 600. The vertical axis is the number of changes for each place, from 0 to 1. Eight dots stand for the alpha chain of mouse, cattle, horse, dog, chicken, clawed frog, carp and spiny dogfish against the human chain. They rise from 0.13 at about 90 million years to 0.7 at 435 million years. A straight line from the origin runs through the cloud. A dashed line at 0.81, the value for human alpha and beta, meets it near 540 million years."}
Changes in the alpha chain against time. Dots: eight animals compared with people, with times from TimeTree [@kumar2022]. Line: the best straight line from the origin. Dashed: the value for human alpha against human beta, and the time at which the line reaches it.
:::

::: example ex:m1-16-date-of-copy (When was the globin gene copied?)
Human alpha and beta differ at 77 of 139 places, so $p = 77/139 = 0.554$. The number of changes for each place is
$$ d = -\ln(1 - p) = 0.807. $$
The line of the figure has the slope $k = 0.0015$ changes in a million years. So the time since the copying is
$$ t = \frac{d}{k} = 538, $$
in million years. The points scatter about the line, some by a third of their height. So read this as "about 500 million years ago", and not as 538.
:::

Workers who used more genes and more species arrive at about 450 to 500 million years [@storz2013]. That fits the carp, which has the pair, and the lamprey, which has not.

## Do it yourself

::: lab lab:m1-16-globins (Compare globins from UniProt) {kind=data data=globins minutes=40 alt="A table with five rows and five columns for five globin chains, half filled with per cent numbers, and beside it a small tree drawn with a pencil."}
You need a computer with a connection, a pencil and paper. With no connection, use the files `sequences.csv` and `identities.csv` of the data set `globins`.

1. *Predict.* You will compare five human chains: alpha, zeta, beta, epsilon and myoglobin. Write down which two you expect to be closest, and which one furthest from all others.
2. *Fetch.* Open www.uniprot.org and choose the tool Align. Enter the accession numbers P69905, P02008, P68871, P02100 and P02144, one on each line, and start it.
3. *Read.* The page shows the five chains laid side by side, and a table with the identity of each pair. Copy the ten numbers.
4. *Look.* Find a histidine, H, that stands in all five rows with an L or an S right before it. Follow the columns: how many of them have the same letter in all five rows?
5. *Draw.* Join the closest pair, then the next, as in @ex:m1-16-join-nearest, until one tree is left.
6. *Your control.* Write the beta chain backwards. Compare it with alpha. It has the same letters, and its order means nothing. What identity do you get now?
:::

::: check chk:m1-16-lab-results
Write down your ten numbers, your tree, and the identity of the backward chain. Which of your predictions held?
:::

::: check chk:m1-16-shark-pair
The spiny dogfish, *Squalus acanthias*, is a small shark. Its alpha chain agrees with your alpha at 51 percent and with your beta at 40 percent. Was the gene copied before or after the lines of sharks and people parted?
:::

---
title: Groups inside groups
---

Take a mouse, a bat, a whale, a sparrow, a duck, a frog and a trout, and sort them. You may choose any feature you like. Sort them by hair and milk: the mouse, the bat and the whale go together, for whales feed their young with milk and have a few hairs. Sort them by feathers: the sparrow and the duck go together. Sort them by four limbs: now the mouse, the bat, the whale, the sparrow, the duck and the frog are one group, and the trout is left out. Add the backbone, and all seven are in.

Now look at how the groups lie. The hair-and-milk group is wholly inside the four-limbs group. The feather group is also inside it, and does not touch the hair-and-milk group. The four-limbs group is wholly inside the backbone group. @fig:e1-03-nested-groups draws this in panel (a). The boxes lie one inside the other or side by side, and no two of them cross.

::: figure fig:e1-03-nested-groups {fig=e1-03-nested-groups width=1 alt="Two panels. Panel a: a large box with the label backbone holds a trout and a smaller box with the label four limbs. That box holds a frog and two boxes that do not touch: one with the label hair and milk, with a mouse, a bat, a whale and a human, and one with the label feathers, with a sparrow and a duck. No box crosses another. Panel b: three circles with the labels wheels, engine and wings overlap. A bicycle has wheels only, a boat has an engine only and a kite has wings only. A car stands where wheels and engine overlap, and an airliner stands in the middle, where all three overlap."}
Two ways that groups can lie. (a) Animals sorted by their features: each box is inside another or beside it. The whale has the traces of four limbs, as Section 6 shows. (b) Things that people make, sorted by their parts: the groups cross, because a maker can put any part into any machine.
:::

::: definition def:e1-03-nested-groups (Nested groups) {lean="none: a definition of life science; the set version is one line and carries no theorem here"}
Groups are **nested groups** when any two of them either lie one wholly inside the other or have no member in common. Two groups that share some members, while each also has members of its own, *cross*, and groups that cross are not nested.
:::

Nested groups are not a law of all sorting. Sort the things that people make, as in panel (b). A bicycle has wheels and no engine, a boat may have an engine and no wheels, and a car has both. So the group of things with wheels crosses the group of things with an engine. An airliner sits in both and in the group of things with wings as well. A person who builds machines can take a good part from one machine and put it into any other. Nothing holds the parts together.

Why do the features of animals hold together? The Swedish naturalist Carl Linnaeus and others had sorted living things into groups within groups long before anybody had a reason for the pattern. Charles Darwin gave the reason in 1859: the pattern is what branching descent leaves behind [@darwin1859]. A common ancestor hands its features to all its descendants, and to nobody else.

::: definition def:e1-03-common-descent (Common descent) {lean="none: an idea about the history of life, with no formal content"}
**Common descent** is the idea that different species come from shared ancestors, by lines of descent that split and then change. Two species are closer relatives when their last shared ancestor lived later. The idea in its widest form says that all living things on Earth share ancestors.
:::

Follow the steps, with hair as the example.

1. In one species of animals with four limbs, a new heritable feature arises and spreads. Say that it is hair.
2. The species splits in two, and gene flow between the two parts ends. Both parts keep the four limbs and the hair, because children inherit from their parents.
3. In one of the two lines a second new feature arises, say wings of skin. The other line does not get it, because the two lines no longer share alleles.
4. The splits go on. Each new feature marks all descendants of the species in which it arose, unless a line loses it again.
5. So the group with wings of skin lies inside the group with hair, and that lies inside the group with four limbs. The groups cannot cross as long as features pass only from parents to children.

The last step names a condition, and it is honest to ask when the condition fails. Bacteria pass pieces of DNA to bacteria that are not their children. There the groups do cross, and Volume E3 shows what biologists do about it. In animals this is rare. Features can also be lost, as snakes lost their legs, and similar features can arise twice.

The last case is easy to see. Sort the animals by "has wings", and the bat stands with the sparrow. This group crosses the group with hair and milk. Is the pattern broken? Look inside the wings, and you find that they are built in two ways. The bat's wing is skin stretched over long fingers. The sparrow's wing is feathers fixed to an arm whose fingers are few and short. "Wing" was one word for two different structures. The next section shows how bones tell such cases apart.

::: evidence ev:e1-03-nesting (Is the nesting in nature, or in the eye of the person who sorts?)
*Question.* People like tidy boxes. Did they choose the features that nest and forget the others?

*Method.* Use two sets of features that have nothing to do with each other. First sort animals by the outside, and then sort the same animals by something that the first sorters could not know, such as the letters of a gene. Compare the groups.

*Control.* Do the same with things that people make: sort them once by material and once by use. If any sorting gave the same groups twice, the test would say nothing.

*Result.* For animals the two sets of groups agree to a high degree [@penny1982], and for made things they do not. A biologist who knows that an animal has hair can predict that it makes milk, that its lower jaw is one bone on each side, and that its red blood cells have lost their nuclei. The hair causes none of these. @sec:do-the-witnesses-agree gives a measured case with five proteins.

*Rules out.* It rules out that the nesting is only a habit of the person who sorts. A habit could not tell in advance what the letters of a gene will say.

*Open.* A few features always disagree. They were lost, or they arose twice, and one feature by itself cannot decide.
:::

How strong is such a pattern? Try a small count.

::: example ex:e1-03-nest-by-chance (Would chance give nested groups?)
Take $n = 8$ animals. Feature A is in four of them. Feature B is in three. If chance had dealt out feature B, how often would the two groups be nested?

There are 56 ways to choose three animals out of eight. The groups are nested in two cases. In the first, all three animals with B also have A; there are 4 ways to choose three out of the four with A. In the second, none of the three has A; there are again 4 ways. So 8 of the 56 choices are nested, and the chance is $8/56 = 1/7$.

One nested pair is no surprise. Now take five more features like B, and let chance deal out each of them on its own. All six fit the group A with chance $(1/7)^6$, which is about 1 in 118,000. The numbers are made up, but each new feature that nests makes chance a poorer explanation.
:::

What of the other idea, that each kind was made on its own? A maker *could* choose to make things in nested groups. A maker could also give milk to one bird and feathers to one frog. The idea of separate creation allows both patterns, and so it predicts neither. Common descent takes a risk. It says that no bat has feathers and no bird has milk glands, among all the species still to be found. If groups based on many independent features crossed as freely as those of machines, common descent of animals would be in trouble.

::: check chk:e1-03-nested-or-crossing
For each pair of groups of animals, say whether the two are nested, and if so, how.

1. Those with a backbone and those with feathers.
2. Those that live in water and those with hair and milk.
3. Those with feathers and those with hair and milk.
:::

::: check chk:e1-03-why-no-cross
Explain in two or three sentences why features that pass only from parents to children cannot give groups that cross, as long as no feature is lost and none arises twice.
:::

::: check chk:e1-03-allows-both
A friend says that a maker could have chosen to make life in nested groups. Is the friend right? Why does this idea still get little support from the pattern?
:::

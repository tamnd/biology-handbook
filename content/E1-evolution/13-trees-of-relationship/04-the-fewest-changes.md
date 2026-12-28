---
title: The fewest changes
---

So far the tree was given. Now you have to find it. Lay six animals on a table: a trout, a frog, a lizard, a crocodile, a hen and a mouse. For six species there are hundreds of trees with a root (Chapter 3 gives the rule). Which of them is right?

A detective would list the marks on each animal. So do we, in a table with seven traits. Each cell says yes or no.

| Trait | trout | frog | lizard | crocodile | hen | mouse |
| --- | --- | --- | --- | --- | --- | --- |
| 1 four limbs | no | yes | yes | yes | yes | yes |
| 2 young grow in a sac of water, the amnion | no | no | yes | yes | yes | yes |
| 3 a certain family of hard skin proteins | no | no | yes | yes | yes | no |
| 4 a second smelling organ in the palate of the grown animal | no | yes | yes | no | no | yes |
| 5 young call from inside the egg | no | no | no | yes | yes | no |
| 6 heart with two fully separate lower halves | no | no | no | yes | yes | yes |
| 7 body kept at a constant warm temperature | no | no | no | no | yes | yes |

The cells come from a textbook and from studies of skin proteins, noses, calls and hearts [@openstaxreptiles; @holthaus2018; @silva2017; @rehorek2025; @vergne2008; @edgar2016; @poelmann2014]. The organ of trait 4 is the vomeronasal organ. A snake or a lizard uses it when it flicks its tongue. In trait 5, the "no" of the lizard means that we found no report of such calls.

## Old traits and new traits

A lizard and a crocodile both have scales, a long tail and a cool body. A hen has none of these. Does this put the lizard and the crocodile together?

Think of three sisters. Two keep the family name and one takes a new name when she marries. The two with the old name are not closer to each other than to the third. They share something *old*. If two of them share something *new*, say the same new house, that tells you something about these two.

So it is with traits. A cool body is what the trout and the frog have too. The lizard and the crocodile kept it, and the hen's line changed. An old trait that stayed says nothing about who parted from whom.

::: definition def:e1-13-shared-new-trait (Shared new trait) {lean="none: a term of biology, not a statement of mathematics"}
A **shared new trait** of a group is a trait that arose in the ancestor of the group and was passed on to its members, while the lines outside the group kept the older state.
:::

Books often write "shared derived trait". Willi Hennig, a German student of flies, made it the rule that these traits, and no others, count as evidence for a branch [@hennig1966].

But how do you know which state is the old one? You ask somebody who left early.

::: definition def:e1-13-outgroup (Outgroup) {lean="none: a term of biology, not a statement of mathematics"}
An **outgroup** is a species, or several, that parted from the others before these parted from each other. The state of a trait in the outgroup is the best first guess of the old state.
:::

The outgroup here is the trout. It also gives the tree its root: the oldest node is the one that parts the trout from the rest. How do we know that the trout left first? From earlier evidence, as with the sharks in the last section. An outgroup is a decision, and a bad one spoils the result.

## Count by hand

Take a tree and walk up from the root with the table in your hand. Each time a trait changes on the way, make a mark on that line. Use as few marks as you can. @fig:e1-13-fewest-changes shows the marks for two trees.

::: figure fig:e1-13-fewest-changes {fig=e1-13-fewest-changes width=1 alt="Two trees of the same six animals with numbered marks for the changes. In tree a the lizard joins the pair crocodile and hen, and the mouse joins these three. Marks 1, 2, 3 and 5 stand once each. Mark 4 stands once full and once open, on the line to crocodile and hen. Marks 6 and 7 stand twice, on two separate lines. In all there are ten changes. In tree b the hen joins the mouse, then the crocodile and then the lizard. Marks 1, 2, 6 and 7 stand once. Marks 3 and 5 stand once full and once open on the line of the mouse. Mark 4 stands once full and twice open, on the crocodile and on the hen. In all there are eleven changes."}
Seven traits on two trees. A full mark is a trait that appears and an open mark a trait that is lost. The numbers are those of the table. (a) Ten changes. (b) Eleven changes.
:::

*Tree (a)* puts the crocodile with the hen, then the lizard, then the mouse. Trait 1 appears once, above the trout. Trait 2 appears once, above the frog. Trait 3 appears once, on the line to lizard, crocodile and hen. Trait 4 appears with the four limbs and is *lost* once, on the line to crocodile and hen: two marks. Trait 5 appears once, on that same line. So far six marks. Trait 6 is in crocodile, hen and mouse. They are not a clade in this tree, so the trait must appear twice: once in the mouse and once below crocodile and hen. Trait 7 also appears twice, in the mouse and in the hen. The sum is $1 + 1 + 1 + 2 + 1 + 2 + 2 = 10$.

*Tree (b)* puts the hen with the mouse, because both are warm. Then trait 7 needs one mark and trait 6 needs one. But now traits 3, 4 and 5 make trouble. Traits 3 and 5 appear low down, and the mouse has neither, so its line must lose both. The smelling organ appears once and must be lost twice, in the crocodile and in the hen. The sum is $1 + 1 + 2 + 3 + 2 + 1 + 1 = 11$.

Tree (a) explains the table with fewer changes, so we prefer it. The rule is old and has a name, *parsimony*, which means thrift. Walter Fitch wrote down a way to count that a computer can follow for any tree [@fitch1971].

::: principle prin:e1-13-fewest-changes (Prefer the tree with the fewest changes) {scope="traits that change seldom, so that the same change hardly ever comes twice" evidence=ev:e1-13-lungfish lean="none: a rule for choosing between explanations, not a theorem"}
Among the possible trees, prefer the one that explains the traits with the fewest changes. If two trees need the same number, the traits do not decide between them.
:::

## Two traits that lied

On tree (a) the warm body arose twice, and the full wall in the heart arose twice. We call this *convergence*: the same trait, by separate origins. Is that a trick to save the tree? No, for a closer look can test it. Hair holds the warmth in a mouse, and feathers hold it in a hen. So the cell "yes" in the table covers two different things. The researchers who followed the growing hearts in embryos also call the full wall a clear example of convergence [@poelmann2014]. A bat's wing and a bee's wing are another case. You see that they differ as soon as you look inside.

Traits are also *lost*. Snakes have no limbs, and still they lie within the animals with four limbs. Whoever sorts by limbs puts the snake beside the worm. But a loss can be a shared new trait as well. The missing smelling organ is one that the crocodile and the hen share.

Be honest about the result, too. Ten against eleven is a small lead. One more trait on the other side would make a tie. And there is a tie already: a third tree, which you will count in a check question, also needs ten. A check of all 105 trees that have the trout as outgroup shows that no tree needs fewer than ten, and that two trees reach it. *Both* have the crocodile and the hen as sister groups. So the seven traits settle that pair and leave the place of the mouse open. To settle more, we need more traits. The richest store of traits is DNA.

::: check chk:e1-13-third-tree
Tree (c) joins crocodile and hen, then the mouse, then the lizard, then the frog, with the trout as outgroup. Count the changes for each of the seven traits. Which traits cost more than in tree (a), and which cost less?
:::

::: check chk:e1-13-useless-trait
Add a trait 8 to the table: "has a backbone", yes for all six. And a trait 9: "has feathers", yes for the hen only. How many changes does each need on tree (a) and on tree (b)? Which trees can they tell apart?
:::

::: check chk:e1-13-new-or-old
Hair is found in the mouse and in no other animal of the table. For the pair lizard and frog, "no hair" is shared. Why is this no evidence for a branch of lizard and frog?
:::

---
title: Clades and sister groups
---

Shortly before they hatch, young Nile crocodiles call from inside their eggs. When a loudspeaker played these calls to mothers, the mothers answered by digging at the nest [@vergne2008]. Now go to a farm. On the day before the hatching, the chicks call inside their eggs too, and the hen answers [@edgar2016]. Lizards are not known for such calls.

So who is the nearest living relative of the crocodile? It has scales, crawls on four short legs and lies in the sun like a lizard. But the tree says: the birds. Crocodiles and birds are the living members of one branch, and the extinct dinosaurs belong to the same branch [@green2014].

You may feel that this breaks up a group you have known since school: "reptiles". It does, and here is why biologists accept the loss.

## One cut with the scissors

Imagine that the tree is made of string and lies on a table. Take a pair of scissors and make *one* cut, anywhere. A piece falls off. It holds one ancestor and everything that descends from it, as in panel (a) of @fig:e1-13-scissors.

::: figure fig:e1-13-scissors {fig=e1-13-scissors width=1 alt="Two panels with the same tree of trout, lungfish, frog, mouse, lizard, crocodile and hen. In panel a one pair of scissors cuts the line below the node of crocodile and hen, and a shaded area holds these two tips: a clade. In panel b a shaded area holds lizard and crocodile but not hen. Two cut marks are needed to get this group: one below the node of lizard, crocodile and hen, and one on the line to the hen."}
One cut gives a clade. (a) The cut below the node of crocodile and hen frees both, and nothing is missing. (b) To get lizard and crocodile without the hen, you must cut twice. The group leaves out a descendant.
:::

::: definition def:e1-13-clade (Clade) {lean="none: a term of biology; the matching statement on trees with a root suits the Lean partner of Volume E3"}
A **clade** is an ancestor together with all of its descendants, and nothing else. On a tree it is what falls off with one cut.
:::

In this tree crocodile and hen form a clade. So do lizard, crocodile and hen. So do all seven animals. Each tip by itself is a clade too, for a cut close to the tip frees one species. Other books say [[monophyletic-group>]] for the same thing.

Lizard and crocodile without the hen are not a clade. The most recent ancestor of lizard and crocodile is also an ancestor of the hen. If you want the group without the hen, you must cut a second time to take her out.

::: definition def:e1-13-sister-group (Sister group) {lean="none: a term of biology, read from a tree with a root"}
Two clades that part at one node are each other's **sister groups**. The sister group of a clade is its nearest relative on the tree.
:::

The hippopotamus and the whales are sister groups. The birds are the sister group of the crocodiles among living animals. The word has a rider: it depends on the species in the tree. If a fossil is added that parted from the bird line later than the crocodiles did, then this fossil is nearer to the birds. The dinosaurs are such fossils.

## Clades never overlap by half

The clades of one tree have a tidy relation to each other. You have seen it from the other side in Chapter 3, as groups inside groups.

::: proposition prop:e1-13-clades-nest (Two clades of one tree) {lean="none: a statement on finite rooted trees that the text proves in words; the Lean partner of Volume E3 may take it up"}
Take two clades of the same tree with a root. Either they have no member in common, or one lies wholly inside the other.
:::

::: proof
Let the first clade be everything that descends from the ancestor $P$, and the second everything that descends from the ancestor $Q$. Suppose that they have a member $x$ in common. Then $P$ and $Q$ both lie on the way from the root to $x$. On a tree there is one such way, so one of the two comes first on it, say $P$. Then $Q$ descends from $P$, and all descendants of $Q$ are descendants of $P$. So the second clade lies inside the first. If there is no common member $x$, the first case holds.
:::

The proof uses one thing: from the root to a tip there is one way. Where lines join again, as when two species of plants make a hybrid species, this fails, and so does the proposition.

## Groups that leave somebody out

"Reptiles" in the old sense are lizards, snakes, turtles, crocodiles and the tuatara, without the birds. "Fish" in the everyday sense are trout, sharks, lungfish and many more, without the animals with four limbs. Each of these groups needs a second cut.

The trouble with fish is larger than most people expect.

::: evidence ev:e1-13-lungfish (Which living fish is our nearest relative?)
*Question.* Two kinds of living fish have fleshy fins with a bone in the base: the lungfishes and the coelacanth. Which of them is nearer to the animals with four limbs?

*Method.* A large team read the genome of the African coelacanth [@amemiya2013]. They lined up 251 genes that are present once in each of 22 vertebrates, together 100,583 places in proteins, and looked for the tree that explains the letters best.

*Control.* Sharks and their relatives. Their line is known to have left before all the others, so they show which letters are old.

*Result.* The lungfish joins the animals with four limbs first. The coelacanth joins further down.

*Rules out.* The idea, long held by many, that the coelacanth is our nearest living relative among the fishes. One gene by itself had given different answers. Many genes together gave one.

*Open.* Lines that part within a short time leave few changes between the two nodes. For such places on a tree even many genes may not be the last word.
:::

So a lungfish is a nearer relative of you than it is of a trout. "Fish" puts the lungfish with the trout and leaves you out. The word describes a way of life and a shape. It is a good word in a kitchen and at a river, and it is not the name of a branch.

Why do biologists care? A clade lets you *predict*, and a group with a hole does so badly. Here is a test. Nobody has heard a dinosaur hatch. Its nearest living relatives stand on both sides of it: the crocodiles on one side and the birds on the other. Both call inside the egg. A trait that both sides have was probably present in their shared ancestor. So the best guess is that dinosaurs called inside their eggs as well. Had you filed the dinosaur under "reptiles, without birds", you would have looked at lizards and missed it.

A guess of this kind can fail, and that is its worth. Crocodiles and birds both lay eggs with a hard shell, so people inferred hard shells for all dinosaurs. In 2020 a team looked at the eggs of two early kinds, *Protoceratops* and *Mussaurus*, and found that the shells had been soft [@norell2020]. The hard shell seems to have arisen more than once. The tree told the team what to check, and the rock gave the answer.

The rule for the naming of groups follows. Biologists now give names to clades. In that use the reptiles include the birds, or the name is not used at all. You will still meet the old use, in zoos and in old books. Ask then which descendants have been left out.

::: check chk:e1-13-one-cut
Use the tree of @fig:e1-13-scissors. Which of these groups are clades: frog, mouse, lizard, crocodile and hen; trout and lungfish; mouse and lizard; hen? For each group that is not a clade, name who is missing.
:::

::: check chk:e1-13-sister-of-mouse
In the same tree, what is the sister group of the mouse? And of the frog?
:::

::: check chk:e1-13-warm-animals
A friend puts birds and mammals into one group, "animals with warm bodies". Is this a clade? What does the tree say about the warm body?
:::

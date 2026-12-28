---
title: How sure is a branch?
---

Eight votes against four. Is that enough? If you had read the milk gene of another whale, or a stretch a little further on, would you have got nine against three, or five against six? You cannot go back and let evolution run again. But you can ask the letters that you have how much they agree among themselves.

## Draw the columns again

Joseph Felsenstein proposed a way in 1985 [@felsenstein1985bootstrap]. Take the 431 columns of the milk gene and write each on a bead. Put the beads in a bag. Draw one, note its column, *and put it back*. Do this 431 times. You now have a new gene of the same length, made from the old columns. Some columns are in it twice or three times, and some are missing. Count the votes and note the winner. Then do all of it again, a thousand times.

If the columns agree, hippopotamus and whale win in nearly all thousand samples. If the lead hangs on two or three columns, those columns are missing in many samples, and other pairs win often. @fig:e1-13-repeat-samples shows the method and the result.

::: figure fig:e1-13-repeat-samples {fig=e1-13-repeat-samples width=1 alt="Left, a strip of the method: a row of columns of letters, then a new row in which some columns stand twice and some are missing, then a count of votes. Right, bars for four tests of the pair hippopotamus and whale in 1,000 repeated samples. Against the pig: kappa-casein 88 per cent, BRCA1 more than 99 per cent. Against the cow: kappa-casein 56 per cent, BRCA1 61 per cent. A dashed line stands at 95 per cent."}
Repeated samples. Left: a new set of columns is drawn from the old one, with some columns twice and some missing. Right: the share of 1,000 samples in which hippopotamus and whale had the most votes. The counts come from the data of @lab:e1-13-hippo-votes.
:::

Our computer did this for the milk gene. Hippopotamus and whale won in 88 of 100 samples and pig and hippopotamus in the other 12. For the *BRCA1* letters, hippopotamus and whale won in more than 99 of 100. This share is called the *support* of the branch, and trees in papers carry it as a small number at the node. Volume E3 treats this [[branch-support>]] in full. Felsenstein proposed to call a group well supported when it comes back in 95 per cent of the samples or more.

Now the cow. In the test of cow, hippopotamus and whale, the right pair won in 56 per cent of the samples for the milk gene and in 61 per cent for *BRCA1*. Both genes together give 72 per cent. Another thousand samples would give a little more or less, by one or two in a hundred. So these letters lean to a pair that we know to be right from other evidence, and they are far from sure. It is honest to write the number at the node.

::: example ex:e1-13-one-vote-gene (Can one column carry a tree?)
Take a made-up gene with 100 columns. One column votes for a pair, and no column votes for another. How often is this one column missing from a new sample?

Each draw misses it with the chance $99/100$, and there are 100 draws. So the chance to miss it in all draws is $0.99^{100} \approx 0.37$. In 37 of 100 samples there is no vote at all. The pair gets a support of about 63 per cent, although no column speaks against it. A low number can mean conflict, and it can also mean that there is little to go on.
:::

## What the number does not say

A support of 99 per cent is not a chance of 99 per cent that the branch is right. It says that these letters agree among themselves. A clock that runs ten minutes fast agrees with itself each time you look at it.

Letters can agree on a wrong branch. If two distant lines both change fast, they gather many new letters, and by chance many of these are the same. A longer gene then gives *more* wrong votes and a higher support. So the repeat of samples guards against one danger only, the danger of too few letters. Against the other, people take better models of change, other species that break up a long line, and other kinds of traits. This is why the copies in the genome and the ankles from Pakistan counted for so much. They could not make the same mistake as the milk gene.

## A gene has its own tree

There is one more reason why two genes can disagree, and it is not an error at all. Go back to the lines of descent in Chapter 7. The copies of a gene in a population have a family tree of their own. Now let this population become two species, and one of them two again, within a short time. @fig:e1-13-gene-inside-species draws this for three living species.

::: figure fig:e1-13-gene-inside-species {fig=e1-13-gene-inside-species width=1 alt="Two panels. Each shows a species tree as wide grey tubes that end in human, chimpanzee and gorilla; the human and the chimpanzee tube part last. Thin lines inside the tubes show the copies of one gene. In panel a the lines of human and chimpanzee meet inside their shared tube, and the gorilla line joins below. In panel b both lines pass through the shared tube without meeting, and in the older population the chimpanzee line meets the gorilla line first."}
A gene tree inside a species tree. The tubes are the populations, and the thin lines are the copies of one gene. (a) The copies of human and chimpanzee meet first, as the species do. (b) They pass the shared population without meeting, and further down the copy of the chimpanzee meets that of the gorilla first.
:::

Follow the thin lines backwards, from the tips down. In panel (a) the copy of the human and that of the chimpanzee meet within the population that the two species share. In panel (b) this population held two forms of the gene for a long time. The two copies pass through it without meeting. They come down into the older population together with the copy of the gorilla. There, any two of the three can meet first. In one case out of three it is the right pair, and in two cases out of three it is a wrong one.

This is not rare. When the genome of the gorilla was read, about 30 per cent of it grouped the gorilla with the human or with the chimpanzee, in about equal parts [@scally2012]. The species tree is still well known, for the other 70 per cent agree on it. So a tree from one gene is a [[gene-tree>]], and the tree of the populations is the [[species-tree>]]. One gene may tell a true story about itself that is not the story of the species. We need many genes, and the equal parts of the two wrong groupings show us that chance was at work.

::: principle prin:e1-13-many-genes (Many genes for one species tree) {scope="species that reproduce with a partner and parted within a short time" evidence=ev:e1-13-lungfish lean="none: a rule of method that Volume E3 derives from a model of populations"}
The tree of one gene can differ from the tree of the species, with no error in the work. The more genes agree on a branch, and the more equal the votes for the rivals, the better the branch is supported.
:::

::: check chk:e1-13-low-support
A paper gives a support of 52 per cent at one node and 100 per cent at the others. What would you draw at the weak node if you had to be careful? Which work would you do next?
:::

::: check chk:e1-13-fast-clock
Why can a longer gene raise the support of a wrong branch?
:::

::: check chk:e1-13-one-gene-differs
In one gene your letters are closer to those of a gorilla than to those of a chimpanzee. Does this mean that the species tree is wrong? Explain with the tubes.
:::

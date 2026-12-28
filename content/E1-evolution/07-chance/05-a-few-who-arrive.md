---
title: A few who arrive
---

A small brown lizard sits on a twig on an island in the Bahamas. It is a brown anole, *Anolis sagrei*. Biologists brought the first two of these lizards to this small island, one male and one female. All the anoles that live there today descend from them, and every one of them has its genes from that first pair.

How many copies of a gene did the pair bring? Two animals have four. The large island they came from has thousands of lizards and many variants. Four copies cannot hold many of them.

## A small sample starts a large family

In nature a storm can carry a few animals to an island on a floating tree. A bird can drop one seed. A few people can land from one boat. In each case the new population starts with a sample of the old one, and the sample is small.

@fig:e1-07-founders-and-neck shows it in the upper row. The large population on the left has beads with four fillings. Three small groups leave it for three islands. Each group is drawn at random, so each is different. When the islands fill up again, each keeps the mark of its own first group.

::: figure fig:e1-07-founders-and-neck {fig=e1-07-founders-and-neck width=1 alt="Two rows of drawings. The upper row, marked founders: a large circle with many beads of four fillings, three arrows to three small groups of four beads each, and beside them three larger circles full of beads. The first island has mostly filled beads, the second mostly striped and hollow ones, the third hollow and filled ones. The lower row, marked bottleneck: a large circle with many beads of four fillings, an arrow to a narrow neck with four beads of two fillings, and an arrow to a large circle full of beads of these two fillings only."}
Two ways through a small number, a drawing with made-up beads. Upper row: a few leave for three islands, and the old population goes on. Lower row: the whole population becomes small and grows again. In both, the beads after the small number come only from the few.
:::

::: definition def:e1-07-founder-effect (Founder effect) {lean="none: a term of biology, not a statement of mathematics"}
The **founder effect** is a difference in the variants and their shares between a new population and its source. The difference comes from the chance of who the few founders were.
:::

The founder effect is drift in one large step. The rules that you know still hold, with the number of gene copies in the founders as $N$. The mean over many islands is right, and each single island is off. The expected variety is multiplied by $1 - 1/N$.

::: example ex:e1-07-one-pair (What does one pair bring?)
Two lizards bring $N = 4$ copies of each gene.

*The expected variety.* The factor is $1 - 1/4 = 0.75$. So on average three quarters of the variety come along with a single pair. This is more than most people guess.

*A common variant.* A variant with a share of 0.5 is missing among the four copies with a chance of $0.5^4 = 0.06$. It comes along almost always.

*A rare variant.* A variant with a share of 0.05 is missing with a chance of $0.95^4 = 0.81$. In 8 of 10 cases it stays behind. But if it comes, its share jumps from 0.05 to at least 1/4, which is five times as much.
:::

So a small sample keeps most of the variety, as measured by two random copies, and loses most of the rare variants. A few rare ones become common, at one stroke. Which ones? Those that happened to be on the boat.

## An experiment with seven islands

Can a founder effect be tested? In most cases nobody saw the founders arrive. In the Bahamas biologists were the storm.

::: evidence ev:e1-07-anoles (Does the mark of the founders last when selection acts too?)
*Question.* If several islands start with different random pairs, do the islands stay different while selection changes the lizards?

*Method.* Jason Kolbe and others chose seven small islands. On each they released one male and one female brown anole, taken at random from the same larger island. They followed the genes and the body shape of the populations over the years of the experiment [@kolbe2012].

*Control.* All pairs came from one source, and the choice was random. So differences between the islands at the start came from the draw and from nothing else. The seven islands are repeats of each other.

*Result.* On these islands the plants are narrower than in the source. In all seven populations the hind legs became shorter, which is the direction that the authors had predicted for life on narrow plants. But the islands did not become alike. Differences in genes and in shape that came from the founding pairs lasted to the end of the experiment.

*Rules out.* It rules out the idea that selection soon wipes out the mark of the founders. It also rules out the idea that chance is everything, because all islands changed in the same direction.

*Open.* The test covers the years of one experiment. It cannot say whether the mark is still there after hundreds of generations.
:::

Selection and chance were both at work in the same lizards. The common direction is the sign of selection, and the lasting difference is the sign of the founders. A study of one island could not have told them apart.

## People of one island

The same thing has happened to people. On the small island of Pingelap in the western Pacific, some people see no colours at all. Bright light hurts their eyes, and in daylight they cannot see fine detail. The condition is called achromatopsia, or total colour blindness.

::: case case:e1-07-pingelap (A rare allele on a small island)
In most of the world between 1 in 20,000 and 1 in 50,000 people have total colour blindness from birth. Among the people of Pingelap it is 4 to 10 in 100, and about 30 in 100 have one copy of the allele and see colours [@winick1999]. The condition is [[recessive]]. The allele is a change of one amino acid in the gene *CNGB3*, which cells of the eye need to answer to light [@sundin2000].

Why there? The geneticists point to a typhoon in the late 18th century. It cut the population down to a small number, and afterwards the island had little contact with others [@winick1999]. Accounts of the event speak of about 20 survivors. We could not check that number in a source from the time, so take it as a rough size.

Suppose that there were 20 survivors with 40 copies of the gene, and that one copy was the rare allele. Its share was $1/40 = 0.025$. If 1 in 30,000 people have two copies, the share is usually about 0.006, so this one step made it about four times as common. The step is chance. In the small population of the next generations chance had more room, and the share went up further.
:::

::: example ex:e1-07-pingelap-share (How common is the allele today?)
Let $p$ be the share of the allele. If people have children without regard to this gene, a person has one copy with the chance $2p(1-p)$ and two copies with the chance $p^2$.

*From the carriers.* About 30 in 100 people have one copy. $2p(1-p) = 0.30$ gives $p = 0.18$, because $2 \times 0.18 \times 0.82 = 0.295$.

*Check with the condition.* Then $p^2 = 0.18^2 = 0.03$, or 3 in 100 people. The count was 4 to 10 in 100.

The two agree only roughly. The numbers of people are small, and on an island many couples share ancestors, which raises the number of people with two copies.
:::

The people of Pingelap are not a "less healthy" population. Every person in the world carries some recessive alleles that would do harm in two copies. In a large population each of them is rare, so two copies seldom meet. In a small one chance makes most of these alleles vanish and a few common. On Pingelap it was this one.

One caution belongs here. We tell the story of Pingelap because an allele became common there. On other islands nothing special may have come up, and then nobody writes about them. A single case shows that a founder effect can happen. It cannot show how often.

::: check chk:e1-07-founder-share
Ten plants reach a new island. In the old population a variant of a gene has a share of 0.02. What is the chance that none of the 20 gene copies on the island is of this variant? If one copy is, what is its share now?
:::

::: check chk:e1-07-anole-one-island
Suppose that the biologists had used one island instead of seven, and had found lizards with short hind legs there after some years. Which two explanations could they not have told apart?
:::

::: check chk:e1-07-pingelap-need
A web page says, "The people of Pingelap became colour blind because it helped them to fish at night." What evidence would you need for this claim? Which explanation do the population numbers already give?
:::

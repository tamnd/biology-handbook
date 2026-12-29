---
title: Sheets from a liquid
---

Drop the cocoon of a silkworm into hot water. After a while its glue softens, and you can find the end of a thread. Pull, and it comes, and goes on coming. One cocoon is one thread, 900 to 1,500 metres long [@kunz2016]. The worm made it out of a liquid that was stored in its body.

The worm works in water, at the warmth of the room, and the thread does not dissolve in water afterwards. How?

## A chain that repeats itself

Silk of the silkworm is mostly one protein, fibroin.

::: definition def:m1-07-fibroin (Fibroin) {lean="none: a term of biochemistry, not a statement of mathematics"}
**Fibroin** is the protein that forms the thread of silkworm silk. Its large chain repeats short pieces of glycine, alanine and serine many times over.
:::

The large chain has 5,263 residues. Cong-Zhao Zhou and co-workers read its whole gene in 2000 [@zhou2000]. A typical stretch reads like this:

GAGAGSGAGAGSGAGAGSGAGAGSGAGAGS

Glycine at each second place, and alanine or serine between. The piece GAGAGS comes 432 times. Together glycine, alanine and serine make up 88 percent of the chain, the three smallest side chains of all.

::: example ex:m1-07-count-the-repeats (How much of the chain is this one piece?)
The piece GAGAGS has 6 residues and comes 432 times. That is $432 \times 6 = 2592$ residues, or
$$ \frac{2592}{5263} = 0.49 $$
of the chain, about half. Stretched out, with \qty{0.349}{nm} for each residue, the whole chain is
$$ 5263 \times 0.349 = 1837 $$
nanometres long, or \qty{1.8}{\micro m}.
:::

## Flat sheets, closely stacked

The side chains of a stretched chain point up and down in turn (Chapter 4). In GAGAGS all glycines then stand on one side, and all alanines and serines on the other. Hydrogen bonds join strand to strand, and a flat sheet forms.

Richard Marsh, Robert Corey and Linus Pauling worked out in 1955 how such sheets lie on each other: glycine side to glycine side, and alanine side to alanine side [@marsh1955]. All side chains are small, so the sheets pack closely and evenly. This is a tiny crystal, and @fig:m1-07-silk-sheet shows how it stands in the thread. Chengchen Guo and co-workers measured the crystals with X-rays: about 3 by \qty{3}{nm} wide, and \qty{14}{nm} long along the thread [@guo2018].

::: figure fig:m1-07-silk-sheet {fig=m1-07-silk-sheet width=1 alt="Panel a: four sheets seen from the edge, each a zigzag line. Small dots marked G stand on one side of each sheet and larger balls marked A on the other. The sheets are stacked so that G faces G at a small distance and A faces A at a larger distance. Panel b: a piece of thread, with small blocks of parallel lines that lie along the thread and loose wavy chains that run from block to block. Arrows at both ends show the pull."}
Order and disorder in a silk thread. (a) Stacked sheets, as in the model of Marsh, Corey and Pauling. G is glycine, A stands for alanine or serine. (b) Crystals tied together by loose chains. A drawing, not to scale.
:::

Less than half of the thread is crystal, about 46 percent [@guo2018]. The rest of the chain lies loose between the crystals, and one chain runs through many of them. Each part gives something.

- The crystals are the knots. To pull one apart you must break many hydrogen bonds at the same time, and that takes a large force.
- The loose stretches are the give. They straighten under a pull, so the thread stretches by about a fifth before it breaks [@guo2018].

Spiders do the same with another sequence. Their crystals are rows of alanine, joined by loose chains rich in glycine [@gosline1999].

::: remark
Yasuhiro Takahashi and co-workers measured silk again in 1999. In their best fit the alanines of neighbour strands point up and down in turn, and not all to one side [@takahashi1999]. @fig:m1-07-silk-sheet shows the older model. Both have flat sheets of small side chains, closely packed.
:::

## Liquid in the gland, solid in the air

Now to the trick. If these chains form crystals so readily, why does the worm not have a stone in its belly?

The answer is like that for collagen in @sec:collagen-from-cell-to-tendon: ends that do not repeat keep things in order. Marlene Andersson and co-workers sum up the steps [@andersson2016]:

1. In the rear part of the gland the chains are made and stored in water, at a high concentration. The pH is above 7.5. The chains are loose and stay dissolved.
2. On the way forward the pH falls to about 6.2. Near pH 6 the N ends of the chains change shape and join. Now the chains hang together at their ends.
3. The duct narrows from about 400 to 50 micrometres. The liquid runs faster in the middle than at the wall, and this pulls the chains straight, side by side.
4. The worm draws the thread out. Stretched chains lie next to each other, form sheets, and push the water out. The thread is solid.

::: evidence ev:m1-07-pull-faster (Is the sequence enough to set the strength?)
*Question.* The same worm has the same gene all its life. Does its silk always have the same strength, or does it matter how the thread is drawn?

*Method.* Majibur Khan and co-workers did not wait for a cocoon. They pulled the thread straight out of silkworms of one breed with a small machine, at four speeds from 60 to 240 centimetres a minute. Then they tested the threads [@khan2008].

*Control.* The slowest speed is the control for the faster ones. The breed, and so the protein, was the same.

*Result.* The faster the pull, the stronger the thread. It was thinner, about \qty{8}{\micro m} at the highest speed. Its chains were better lined up along the thread, and more of them were in sheets. The part that was crystal hardly changed.

*Rules out.* That the sequence settles the strength by itself. The same protein gives a stronger or a weaker thread.

*Open.* It is not so for each silk. The eri silkworm, another moth, spins equally strong silk at all speeds tested [@yazawa2022]. The reason is open.
:::

## Three fibres side by side

Three proteins with three shapes have answered the two questions of @sec:tendon-and-jelly. @cmp:m1-07-three-fibres puts them next to each other.

::: compare cmp:m1-07-three-fibres (Three ways to be strong)
| | Collagen | Keratin of hair | Silk fibroin |
| --- | --- | --- | --- |
| Shape of the chain | stretched left-handed helix, three in a rope | alpha helix, two in a rope | flat strands in sheets |
| Sequence that repeats | G X Y, by threes | oily at a and d, by sevens | GAGAGS, by twos and sixes |
| What holds chain to chain | hydrogen bonds across the rope | oily stripes | hydrogen bonds in the sheet |
| What ties the ropes or crystals | covalent links between lysines | sulfur bridges | the chains themselves, which run from crystal to crystal |
| Tensile strength in tests | 50 to 100 MPa, or a little more | 150 to 270 MPa, by speed | 300 to 500 MPa, and more in some tests |
| Stretch before it breaks | small | large, larger when wet | middle |
:::

The strengths of tendon and silk are from a review [@wagner2025], those of hair from the tests above [@yu2017].

All three have one thing in common. The sequence is dull. A short pattern comes back hundreds of times, so that each part of the chain fits each part of its neighbour. A protein with a pocket needs each residue at its own place. A fibre needs the same few residues everywhere.

::: check chk:m1-07-one-big-side-chain
Suppose tyrosine, with its large ring, stood in the place of each second alanine in the GAGAGS pieces. What would happen to the stack of sheets and to the thread?
:::

::: check chk:m1-07-back-to-jelly
Suppose you dissolve silk, pour it out flat and let it dry without any pull. Do you expect a film as strong as the thread? Compare with gelatin and tendon.
:::

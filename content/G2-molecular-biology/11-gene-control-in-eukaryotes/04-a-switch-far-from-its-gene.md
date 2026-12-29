---
title: A switch far from its gene
---

On an island at the tip of Florida, dozens of cats walk about in the house where Ernest Hemingway once lived. Many have too many toes. The front paw of a cat has five; some of these have six or seven, and the paw looks like a mitten. The extra toes run in the family as a dominant character.

In 2008 Laura Lettice and co-workers found the change behind it. It is one letter of DNA [@lettice2008]. It lies inside a gene called *Lmbr1*, in an [[intron]], a part that is cut out of the message. And *Lmbr1* has nothing to do with toes.

The gene that matters is *Shh*. Its protein, Sonic hedgehog, tells the cells of a growing paw which side is which. In a normal bud of a paw a small group of cells at the back edge makes it. In the cats with extra toes some cells at the *front* edge make it too. The changed letter lies about a million base pairs away from *Shh* [@lettice2003]. @fig:g2-11-far-switch shows the distance to scale.

::: figure fig:g2-11-far-switch {fig=g2-11-far-switch width=1 alt="Top left, a round paw bud with an orange patch at its back edge, and a cat paw print with five toes. Top right, a paw bud with orange patches at both edges, and a paw print with seven toes. Bottom, a line of one million base pairs. The gene SHH is a thin mark near the right end. The gene LMBR1 is a wide box near the left end, and an orange mark inside it is the switch. A bar shows 100,000 base pairs."}
Above: where the cells make Sonic hedgehog (orange) in the bud of a paw, and the paw that follows. This is a drawing. Below: the same region in human DNA, to scale (Ensembl [@ensembl2026]).
:::

How can a letter act on a gene that is a million letters away? The answer had begun 27 years before, with a virus and a rabbit.

## The surprise of 1981

In Zurich, Julian Banerji, Sandro Rusconi and Walter Schaffner put the beta-globin gene of a rabbit into human cells. The cells were HeLa cells, which never make haemoglobin, and they read the rabbit gene hardly at all. Then the three added a piece of DNA from the virus SV40. Now there was about 200 times as much message [@banerji1981].

That could have been a new promoter from the virus. So they moved the piece.

::: evidence ev:g2-11-both-ways (A piece of DNA that works in both directions)
*Question.* Does the piece from the virus act as a promoter that must stand in front of the gene, in the right direction?

*Method.* The same gene was built with the piece in several places and in both directions. Each version went into HeLa cells, and after 2.5 days its RNA was counted (@fig:g2-11-both-ways) [@banerji1981].

*Control.* The gene without the piece. And the front end of the RNA: about 90 percent began at the usual start of the globin gene, so the gene used its own promoter. The piece had to be on the same DNA as the gene.

*Result.* The piece worked in either direction. It worked 1,400 base pairs in front of the start and also 3,300 base pairs behind it, on the far side of the gene.

*Rules out.* That it is a promoter, or a road on which the polymerase must run to the gene.

*Open.* How it acts over the distance.
:::

::: figure fig:g2-11-both-ways {fig=g2-11-both-ways width=1 alt="Five lines of DNA, each with a globin gene as a box and an arrow for its message. Line 1 has no other piece and a dashed arrow. In lines 2 and 3 an orange piece with an arrowhead stands 1,400 base pairs in front of the start, pointing right in line 2 and left in line 3. In lines 4 and 5 it stands 3,300 base pairs behind the start, pointing right and left. Lines 2 to 5 have full arrows."}
The test of 1981 as a scheme. The orange arrowhead is the piece from SV40 with its direction. A full arrow means much message.
:::

The finders gave such a piece the name [[enhancer>]]: a stretch of DNA with sites for transcription factors that raises the reading of a gene from a distance, in either direction. They did not have to wait long for enhancers in animals. Within a few years the first were known in genes of antibody chains, and there they work only in the cells that make antibodies [@schaffner2015].

::: compare cmp:g2-11-promoter-enhancer (Promoter and enhancer)
| | Promoter | Enhancer |
| --- | --- | --- |
| Place | at the start of the gene | in front, behind, or inside an intron, near or far |
| Direction | fixes where RNA begins and which way it grows | works both ways round |
| Its job | RNA polymerase begins here | raises how often the polymerase begins |
| Number for one gene | one or a few | often several |
| What binds | general factors and the polymerase, and other factors | transcription factors that differ from cell to cell |
| Length | about 100 base pairs around the start | 200 to 1,500 base pairs [@schaffner2015] |
:::

One word of Chapter 10 helps here. An enhancer is a place, not a product. It acts in *cis*, on genes of the same DNA molecule, and a second copy of the DNA elsewhere in the cell cannot do its work.

## Take it out, put it in

A match of letter and toe is a clue. To test the switch you must remove it. Tomoko Sagai and co-workers bred mice without the piece in *Lmbr1*. *Shh* itself was whole. The buds of the legs made no Sonic hedgehog, and the legs came out short, with the far parts missing. Elsewhere in the body the gene worked [@sagai2005]. So this enhancer serves the legs and no other place. *Shh* has other enhancers for other places.

Snakes come from animals with legs. Their enhancer is still there, with many changed letters. Evgeny Kvon and co-workers put enhancers of several animals into mice in place of the mouse piece. With the piece from a human or a fish the mice had normal legs. With the piece from a python or a cobra the legs stayed as stumps. When one lost site for a transcription factor was put back into the snake piece, the legs came back [@kvon2016].

Look at what did not change in the cats, the mice and the snakes: the protein. A change in the protein would hit all places where Sonic hedgehog works, among them the brain. A change in one switch alters one place. This is why many differences between animals lie in switches, and Volume D3 takes this up.

::: example ex:g2-11-how-far (How far is a million base pairs?)
Each pair adds \qty{0.34}{nm} to a straight double helix.

*Stretched.* $10^6 \times 0.34 = 340000$ nanometres, which is \qty{340}{µm} or a third of a millimetre.

*In the nucleus.* A nucleus is about \qty{10}{µm} wide. The stretch is 34 times as long.

So the DNA between the switch and its gene must be folded, and folding can bring the two close. Section 6 looks at a loop that was measured.
:::

::: check chk:g2-11-enhancer-or-promoter
You find a piece of DNA of 400 base pairs. In front of a test gene it gives 50 times as much message. Which two more versions do you build to decide whether it is an enhancer or a promoter?
:::

::: check chk:g2-11-one-copy-deleted
A mouse has one normal chromosome and one on which the leg enhancer of *Shh* is missing. On this second chromosome the gene *Shh* is whole. On the first chromosome *Shh* itself is broken, but the enhancer is whole. Do the buds of the legs make working Sonic hedgehog?
:::

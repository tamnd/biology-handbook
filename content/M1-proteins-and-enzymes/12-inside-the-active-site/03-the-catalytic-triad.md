---
title: The catalytic triad
---

Along the chain of chymotrypsin amino acid 57 is a histidine, 102 is an aspartate, and 195 is the serine that takes the acyl group. In the sequence they are far apart. Then the crystal structure came [@matthews1967]. In the folded protein the three stand side by side in a row.

## Three in a row

@fig:m1-12-triad is drawn from the coordinates of a later and sharper structure, entry 4CHA of the Protein Data Bank [@tsukada1985]. Follow the row from right to left.

- The oxygen of serine 195 lies \qty{0.28}{nm} from a nitrogen of histidine 57. That is the length of a hydrogen bond.
- The other nitrogen of the same histidine lies \qty{0.26}{nm} from an oxygen of aspartate 102. That is a short hydrogen bond.
- Aspartate 102 is buried. Its charge points at the histidine and not at the water outside.

So the serine touches the histidine, and the histidine touches the aspartate. The histidine ring has a nitrogen on either side, so it can stand in the middle and hold a neighbour with each hand.

::: figure fig:m1-12-triad {fig=m1-12-triad width=1 alt="Panel a: chymotrypsin as a ribbon with the three side chains of the triad as thick sticks between two barrels of strands. Panel b: from left to right aspartate 102 with a minus sign, the ring of histidine 57 and serine 195. A dashed line of 0.26 nanometres joins the aspartate and the histidine, and one of 0.28 nanometres joins the histidine and the oxygen of the serine."}
The catalytic triad of chymotrypsin, drawn from the coordinates of entry 4CHA [@tsukada1985]. (a) The place of the three side chains in the fold. (b) The same three, enlarged, with the measured distances. Hydrogen atoms are not seen in this crystal and are not drawn.
:::

::: definition def:m1-12-triad (Catalytic triad) {lean="none: a name of an arrangement of side chains"}
A **catalytic triad** is a set of three side chains in an active site that are joined in a row by hydrogen bonds. One attacks the substrate, one moves its proton, and an acid holds the second in place. In chymotrypsin they are serine 195, histidine 57 and aspartate 102.
:::

An enzyme that cuts proteins with such a serine is called a serine protease. Trypsin of the pancreas is another. Subtilisin, from soil bacteria, has the same triad on a different fold [@carter1988], a story of Chapter 16, Families of proteins.

## What the row does

A serine in water is a poor nucleophile. Its oxygen has lone pairs, but it also holds a hydrogen. If the oxygen attacks a carbon while it still has this hydrogen, it ends with three bonds and a positive charge, and that costs much energy.

Now put the histidine beside it. As the oxygen turns to the substrate, the free nitrogen of the ring takes the hydrogen as a proton. The oxygen attacks with an electron pair and does not end with a positive charge. This is acid-base catalysis.

The histidine becomes positive, and the negative aspartate next to it makes that easier. The aspartate also keeps the ring turned the right way, with the free nitrogen towards the serine.

## Does the proton go further?

For some years many people read the row in another way. The buried acid was found in 1969 [@blow1969]. It was then thinkable that the proton moves two steps at once: from serine to histidine on one side, and from histidine to aspartate on the other. The aspartate would end up with it.

The first drawing has a charge on the histidine and one on the aspartate. The second has no charge on either. X-rays could not decide it, because X-rays are bent by electrons, and a hydrogen has hardly any. Neutrons are bent by nuclei, and they see hydrogen well.

::: evidence ev:m1-12-neutron (Where is the proton?)
*Question.* When the histidine of the triad has taken the proton, does it keep it, or does the aspartate get it?

*Method.* Anthony Kossiakoff and Steven Spencer put a crystal of trypsin into a beam of neutrons. On its serine sat a molecule that looks like the halfway stage of the reaction. The map showed detail down to \qty{0.22}{nm} [@kossiakoff1981].

*Control.* The two ideas predict a hydrogen in two different places on one map. Other hydrogens of the same map show whether the method can see one at all.

*Result.* The hydrogen sat on the nitrogen of histidine 57. The aspartate had none.

*Rules out.* A pathway in which the aspartate is the group that takes the proton. The base is the histidine.

*Open.* A crystal shows a resting place and not the motion. How strong the short hydrogen bond between histidine and aspartate becomes was argued over for years.
:::

The aspartate is no spare part, however. In trypsin it was changed into asparagine, which has the same shape and no charge, and the enzyme became about 10,000 times less active at neutral pH [@craik1987]. A crystal pointed to a reason [@sprang1987]. The hydrogen of the histidine ring can sit on either nitrogen, and here it probably sat on the one that faces the serine. That nitrogen cannot take another one.

## Measure it yourself

The places of these atoms are public. You need a pencil and the theorem of Pythagoras in three directions.

::: lab lab:m1-12-measure-a-site {kind=data data=active-sites minutes=40 alt="A table of the places of ten atoms, from which the distances in the active sites of chymotrypsin, lysozyme and carbonic anhydrase are worked out."}
Measure three active sites from their coordinates.

The table gives places of atoms in ångströms, copied from the Protein Data Bank; 10 ångströms are 1 nanometre. The letters after the number are the names of the atoms in the file.

| Entry | Atom | x | y | z |
| --- | --- | --- | --- | --- |
| 4CHA | serine 195, OG | 7.064 | 1.309 | 40.579 |
| 4CHA | histidine 57, NE2 | 7.543 | 3.983 | 41.320 |
| 4CHA | histidine 57, ND1 | 8.197 | 5.151 | 43.007 |
| 4CHA | aspartate 102, OD1 | 9.500 | 5.333 | 45.265 |
| 1HEW | glutamate 35, OE1 | 5.546 | 24.201 | 18.417 |
| 1HEW | aspartate 52, OD2 | 9.987 | 21.797 | 22.165 |
| 2CBA | zinc | -6.794 | -1.631 | 15.383 |
| 2CBA | water 263, O | -5.372 | -0.415 | 16.225 |
| 1H6M | sugar unit, C1 | 8.582 | 23.287 | 21.414 |
| 1H6M | aspartate 52, OD2 | 8.669 | 21.961 | 20.834 |

1. The distance of two atoms is the square root of the sum of the three squared differences. Work out the distance from the serine oxygen to NE2 of the histidine. Compare it with @fig:m1-12-triad.
2. Do the same for histidine ND1 and aspartate OD1.
3. Now the pair of 1HEW and the pair of 1H6M. One pair is joined by a covalent bond. Which one?
4. Keep the distance from the zinc to the water. You need it for carbonic anhydrase.

A distance in a crystal is an average over many molecules that shake a little, and its last digit is not certain. Each entry has axes of its own, so never mix atoms of two entries.
:::

::: check chk:m1-12-wrong-nitrogen
In the enzyme with asparagine at place 102 the histidine is still there, at its old place. Why does it no longer help the serine?
:::

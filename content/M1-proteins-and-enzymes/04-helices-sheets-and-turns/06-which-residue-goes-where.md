---
title: Which residue goes where
---

Write the 56 letters of GB1 in a row:

`MQYKLILNGKTLKGETTTEAVDAATAEKVFKQYANDNGVDGEWTYDDATKTFTVTE`

Nothing in this row says "helix". Yet the chain folds in the same way each time. Something in the letters must favour one shape here and another there.

## A shape with two faces

Take the first strand, `YKLIL`, residues 3 to 7. In a strand the side chains point up and down in turn. So tyrosine 3, leucine 5 and leucine 7 point to one side, and lysine 4 and isoleucine 6 to the other. In GB1 the first side is the one with the helix, and the second is the one with the water. @fig:m1-04-wheel shows it on the right.

::: figure fig:m1-04-wheel {fig=m1-04-wheel width=1 alt="Left: a circle that stands for a helix seen from its end. Fourteen side chains stand round it, 100 degrees apart. Those that point down to the sheet, alanine 23, 26 and 34, phenylalanine 30 and tyrosine 33, are mostly oily; those that point up to the water are mostly polar or charged. Right: a strand from its edge, residues 3 to 7. Tyrosine 3, leucine 5 and leucine 7 point up to the helix, lysine 4 and isoleucine 6 point down to the water."}
Two faces. Left: the helix of GB1 from its end, residues 23 to 36, each 100 degrees from the last. Right: strand 1 from its edge. The colours stand for oily, polar, positive and negative side chains, and the signs mark the charges. Such a picture of a helix is called a helical wheel.
:::

In a helix the pattern is different. Each residue stands 100 degrees further round. So residues 3 or 4 places apart point to nearly the same side: three steps make 300 degrees and four make 400, which is a full turn and 40. In GB1 alanine 26, phenylalanine 30 and alanine 34 point to the sheet, and so does alanine 23.

::: remark rem:m1-04-two-periods (The two rhythms, a rule of thumb)
Oily residues at every second place fit a strand with one oily face. Oily residues at every third or fourth place fit a helix with one oily face.
:::

The reason is the [[hydrophobic-effect|hydrophobic effect]] of Volume F2, Chapter 5: oily side chains that are packed together leave the water around them more free. A chain with the rhythm of 3 and 4 can cover its oil by turning into a helix, and one with the rhythm of 2 by joining a sheet.

::: example ex:m1-04-two-rhythms (Two made-up pieces)
Which shape fits `LKALEKLLKA` and which fits `VTVKVEVRI`? Both are made up.

The oily residues of the first piece are L1, A3, L4, L7, L8 and A10. On a wheel they stand at 0, 200, 300, 240, 340 and 180 degrees, all in the half circle from 180 to 360. The four others stand at 100, 40, 140 and 80, in the other half. This is a helix with two faces.

In the second piece V1, V3, V5, V7 and I9 are oily. The step is 2 throughout. This is a strand with two faces.
:::

## Each residue has a leaning

Nick Pace and Martin Scholtz brought together measurements of helices in proteins and in short chains, and asked what it costs to put each residue in the middle of a helix [@pace1998]. Alanine is the best, so it is set to zero.

| Residue | Cost in a helix (kJ/mol) | In helix, of all in our ten proteins | In strand |
| --- | --- | --- | --- |
| alanine | 0 | 101 of 236 | 52 |
| leucine | 0.9 | 75 of 182 | 51 |
| glutamic acid | 1.7 | 52 of 96 | 8 |
| isoleucine | 1.7 | 39 of 110 | 41 |
| valine | 2.6 | 57 of 157 | 62 |
| threonine | 2.8 | 34 of 133 | 36 |
| glycine | 4 | 23 of 187 | 29 |
| proline | more than 4 | 14 of 96 | 7 |

What stands behind these numbers?

- *Alanine* has a small side chain that still closes the right half of the map. It loses little when the helix forms.
- *Glycine* has more freedom than all others in the open chain. A helix takes this freedom away, and that costs [[entropy]] (Volume F2, Chapter 11).
- *Valine*, *isoleucine* and *threonine* fork at the first atom of the side chain. In a helix the fork sits close to the backbone of the turn before. In a strand there is room for it.
- *Proline* has no hydrogen on its nitrogen, so one bond of the helix is missing. Its ring also bumps into the residue before it. Within a helix it makes a bend [@vonheijne1991]. In the first turn it does no harm, since there the NH groups have no partner anyway. In our ten proteins 14 of 96 prolines stand in a helix, and 11 of the 14 are its first or second residue.

In our ten proteins 462 of 2,174 residues are strand, or 21 in 100. Of the valines it is 62 of 157, or 39 in 100. So valine stands in strands almost twice as often as a residue in general, and glutamic acid less than half as often.

So can we read the shape from the letters by adding up the leanings? Without proline, the whole range from the best to the worst is about \qty{4}{kJ/mol}, not much more than the energy of heat motion. A leaning is a push and not an order.

## How do we know? Eleven residues in two places

Daniel Minor and Peter Kim put the question in its sharpest form, and they did it in GB1.

::: evidence ev:m1-04-chameleon (Do eleven residues decide their own shape?)
*Question.* Is the shape of a stretch fixed by its own residues, or by the rest of the protein around it?

*Method.* They designed one sequence of eleven residues. In one protein they put it in a place of GB1 that is helix. In a second protein they put it in a place that belongs to the sheet. The rest of GB1 stayed as it was [@minor1996].

*Control.* The two proteins contain the same eleven residues, so a difference in shape cannot come from them.

*Result.* Both proteins folded like GB1. The same eleven residues were helix in the one and strand in the other. The authors called the piece the chameleon.

*Rules out.* That a stretch of eleven residues always carries its shape within itself.

*Open.* The piece was designed for this experiment. A stretch with a strong leaning to one shape may not give way so easily. How much each part counts in a common protein is a question of numbers, and Chapter 6 takes it up.
:::

This answers your second prediction. The same two people had measured the leaning of all residues for a strand in GB1, and had seen something alike. In the middle of the sheet the values spread over about \qty{8}{kJ/mol} [@minor1994sheet]. In a strand at the edge the same exchanges gave different values [@minor1994context].

So keep three layers apart. The map of angles says what is possible for a residue. The leaning says what is a little better or worse. The neighbours in space, most of all the oily core, decide. So a guess from the leanings has a limit, however good the table is. Volume M10 is about programs that do better.

::: check chk:m1-04-same-side
In a helix, which of the residues 14, 15, 16, 17, 18 and 19 point to nearly the same side as residue 12?
:::

::: check chk:m1-04-why-costly
Both glycine and proline are bad for a helix. Give the reason for each. Are the reasons the same?
:::

::: check chk:m1-04-three-layers
A piece `VTVTV` is found as part of a helix in a protein. Does that contradict this section?
:::

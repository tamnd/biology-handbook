---
title: A tag for the lysosome
---

So far one road has led from the endoplasmic reticulum to the outside. But the same road serves cargo that must not go outside. The lysosome, the cell's bag of digestive enzymes, is filled by proteins that are made in the endoplasmic reticulum and pass through the Golgi apparatus, exactly like insulin. Somewhere these enzymes must turn off the road to the outside and go to the lysosome instead. Where, and how? This is the sorting problem, and its answer is a small chemical tag.

## The default road leads out

Start with a plain fact. If a soluble protein in the Golgi apparatus carries no address, it is swept along the constitutive stream and sent out of the cell. Going out is the default. To reach any other place, a protein needs a tag that a reader can grab. So the question is not "what sends the lysosome enzymes out", but "what holds them back and turns them aside". The study of these tags and readers is called [[protein-sorting>]], and it is the work of Volume C2. Here we follow one example all the way through.

## Mannose-6-phosphate, the lysosome tag

The tag for the lysosome is a sugar marker: [mannose-6-phosphate]{.idx}, a mannose sugar with a phosphate group added at one position. An enzyme in the cis Golgi apparatus adds this marker to the sugar chains of proteins bound for the lysosome, and to those proteins only. At the trans side, a receptor in the membrane binds any protein that carries mannose-6-phosphate and gathers it into a vesicle that goes to the lysosome, not to the outside. The acid inside that vesicle then lets the receptor drop its cargo and return for more. @fig:c1-08-sorting-fork shows the fork.

::: figure fig:c1-08-sorting-fork {fig=c1-08-sorting-fork width=0.9 alt="The trans side of the Golgi apparatus with two roads leaving. On the main road a cargo with no tag goes straight out to the cell membrane. On the side road a cargo carrying a small flag, marked mannose-6-phosphate, is caught by a receptor in the membrane and packed into a vesicle heading towards a lysosome."}
The fork at the trans Golgi apparatus. Cargo with no address goes out by default. Cargo that carries mannose-6-phosphate is caught by a receptor and turned aside to the lysosome. Not to scale.
:::

How sure are we that the tag, and not something else, is what sends these enzymes to the lysosome? The cleanest test takes away the readers.

::: evidence ev:sorting (Does the tag decide where a lysosome enzyme goes?)
*Question.* If a cell cannot read the mannose-6-phosphate tag, do its lysosome enzymes still reach the lysosome, or are they sent out by default?

*Method.* Researchers used mouse cells that lacked both of the receptors that read the mannose-6-phosphate tag. They measured how much of the soluble lysosome enzymes the cells kept inside and how much they let out into the medium.

*Control.* They then put one receptor back into the cells and measured again, so the only change was the presence or absence of a reader.

*Result.* Cells with neither receptor sent most of their soluble lysosome enzymes out: they lost 85 percent or more of these enzymes to the medium instead of keeping them inside. Putting a receptor back corrected much of this loss [@kasper1996].

*Rules out.* It rules out the idea that lysosome enzymes find the lysosome on their own. Without a reader for the tag, they take the default road out.

*Open.* The work is on cultured mouse cells, and a small part of the enzymes still reached the lysosome by another route. The receptors also carry other cargo.
:::

The result is clear: take away the reader, and the lysosome enzymes go out of the cell. So the tag, and the reader that grabs it, is what turns these proteins off the road to the outside. Insulin carries no such tag, so it stays on the main road and reaches the blood.

## When the tag is not made

What happens to a child whose cells cannot add the tag at all? The enzyme that writes the mannose-6-phosphate marker can be broken by a change in its gene. Then no lysosome enzyme gets the tag, and all of them take the default road out of the cell. The result is a disease, and it shows the sorting at work in the hardest way.

::: case case:i-cell (A child whose enzymes went the wrong way)
In a condition called I-cell disease, the enzyme that adds the mannose-6-phosphate tag does not work [@meras2022]. Because the tag is never written, the soluble lysosome enzymes carry no address. They are not turned aside at the Golgi apparatus; they are sent out of the cell by the default road and end up in the blood. So the blood of such a child is rich in lysosome enzymes, while the lysosomes themselves are starved of them. Without their enzymes the lysosomes cannot break down worn material, and it piles up inside them as dense inclusions. These inclusions, seen long ago under the microscope, gave the disease its name. A child with this condition has trouble from birth with bones, growth and the heart. This story explains a disease. It is not medical advice.
:::

This disease is one of a family, the [[lysosomal-storage-disease>]] conditions of Volume C6, where a lysosome cannot do its work and undigested material builds up. Most of that family lack one enzyme. I-cell disease is different and telling: the enzymes are made well, but they are sent to the wrong place. A fault in the address, not in the worker, is enough to cause the illness.

::: compare cmp:three-fates (Three fates at the trans Golgi apparatus) {evidence=ev:sorting}
| | Its address | Where it goes | Example |
| --- | --- | --- | --- |
| A protein for export, stored | Packed into a waiting grain | Out at a signal | Insulin |
| A protein with no address | None | Out, by default, all the time | A mesh protein |
| A lysosome enzyme | Mannose-6-phosphate tag | Turned aside to the lysosome | A digestive enzyme |
:::

::: check chk:c1-08-default
A soluble protein reaches the trans Golgi apparatus with no address tag of any kind. Where does it end up, and why?
:::

::: check chk:c1-08-blood-enzymes
In I-cell disease the lysosome enzymes are found at high level in the blood, yet the lysosomes lack them. Explain how both can be true at once.
:::

::: check chk:c1-08-fix-worker
A friend says I-cell disease must be caused by broken lysosome enzymes. Using @case:i-cell, say why this is wrong and what is broken.
:::

---
title: Find a protein's address
---

This chapter says that a protein with an address is found along the export route, in the endoplasmic reticulum, the Golgi apparatus, the vesicles or outside the cell, while a protein with no such address stays in the cytosol. You can test this idea for real proteins, without a microscope of your own, in the Human Protein Atlas. This is a free public atlas that has stained thousands of human proteins and recorded where each one sits in the cell [@uhlen2015; @thul2017]. The work here needs a computer with the web and about an hour.

## Which proteins live on the route?

::: lab lab:protein-places (Where does each protein live?) {kind=data data=human-protein-atlas minutes=60}
*Question.* For a list of proteins, which ones are found along the export route, and which stay in the cytosol? Do the proteins on the route carry a signal sequence, as the chapter predicts?

*Your prediction.* Before you open the atlas, read the nine proteins in the table below and their one-line jobs. For each, write down where you expect it to live: "on the route" (endoplasmic reticulum, Golgi apparatus, vesicles or secreted) or "cytosol". Write your reason in three words.

*You need.* A computer with a web browser. Open the Human Protein Atlas at proteinatlas.org, and for each protein open its "Subcellular" page.

*The proteins.*

| Gene | What the protein does |
| --- | --- |
| INS | insulin, the hormone of this chapter |
| ALB | albumin, the main protein of blood plasma |
| CANX | calnexin, a chaperone that helps new proteins fold |
| GOLGA2 | a protein that holds the Golgi stack together |
| LAMP1 | a protein of the lysosome membrane |
| HEXA | a digestive enzyme of the lysosome |
| GAPDH | an enzyme of sugar breakdown |
| ACTB | actin, a protein of the cell skeleton |
| TUBB | tubulin, a protein of the cell skeleton |

*Steps.*

1. For each gene, open its page in the atlas and find the "Subcellular location" that the atlas reports. Write it down word for word.
2. Sort each protein into one group: "on the route" or "cytosol or skeleton". Count how many fall in each group.
3. For each protein, look up in a database such as UniProt whether it has a signal sequence. Write yes or no.
4. Make one table with four columns: gene, where the atlas puts it, on the route or not, signal sequence yes or no.

*Analysis.* Compare the last two columns. The chapter predicts that every protein on the route carries a signal sequence, and that a protein in the cytosol or on the skeleton does not. Does your table agree? Mark any protein that breaks the rule and write down which column surprised you.

*What could be wrong.* The atlas gives the main location, but some proteins sit in more than one place, so read the whole entry, not the first word. A protein made in one kind of cell may be hard to see in another. A tag added for the staining can, in rare cases, move a protein. And a few proteins reach a compartment by a side route with no signal sequence, so one exception does not break the rule: ask how large a share of your nine fit it.

*Next.* Add a protein of your own choice and predict its address before you look. Try a membrane receptor, such as INSR, the receptor that insulin binds. Does a protein that sits in the cell membrane take the export route too?
:::

The pattern you should find is in @fig:c1-08-hpa-classes: the proteins with a job inside the endoplasmic reticulum, the Golgi apparatus, the lysosome or the blood are stained in those places, and they carry a signal sequence; the enzymes and skeleton proteins of the cytosol are stained through the cell body and carry none. One protein breaks the rule. GOLGA2 sits on the outside of the Golgi stack and holds it together. It is made in the cytosol and never enters the endoplasmic reticulum, so it needs no signal sequence and has none [@uniprotgolga2]. Another protein is worth a pause. A lysosome enzyme such as HEXA is a soluble protein that took the whole route of this chapter, and it was turned aside at the trans Golgi apparatus by the mannose-6-phosphate tag of @sec:a-tag-for-the-lysosome. So it lives on the route, yet it ends inside the cell, not outside.

::: figure fig:c1-08-hpa-classes {fig=c1-08-hpa-classes width=0.95 alt="A grid with one row for each of nine genes and one column for each place a protein can sit: the endoplasmic reticulum, the Golgi apparatus, the lysosome, the membrane, outside the cell, and the cytosol. Each column carries a small icon of its place. A filled dot marks where the atlas puts each protein, and a last column has a tick for a protein with a signal sequence and a dash for one without. A dashed line parts the six proteins on the route from the three proteins of the cytosol and skeleton below. All on the route have a tick but GOLGA2; the three below have a dash."}
Where the nine proteins of @lab:protein-places are stained, drawn as a grid of the kind the atlas shows. Top: six proteins on the export route. Five carry a signal sequence; GOLGA2, which holds the Golgi stack from the outside, does not. Bottom: three proteins of the cytosol and the skeleton, which carry none. The real images are photographs of stained cells in the atlas.
:::

::: check chk:c1-08-predict-route
Before looking it up, where do you expect albumin, the main protein of blood, to be stained inside a liver cell: in the cytosol, or along the export route? Say why.
:::

::: check chk:c1-08-skeleton-protein
Actin is stained through the cell body and has no signal sequence. Which group does it fall in, and does this agree with the chapter?
:::

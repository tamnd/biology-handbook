---
title: Glucose has the first word
---

Go back to the first flask. In its first hours glucose and lactose were there together. Lactose lifts the repressor, so the genes for lactose should have been open. They were nearly closed. So glucose has a say too, and in *E. coli* it has the first word.

::: definition def:g2-10-catabolite-repression (Catabolite repression) {lean="none: a term of physiology"}
**Catabolite repression** is the low reading of genes for other foods as long as a cell takes in a food that it grows on better, such as glucose.
:::

The name is older than the explanation. People thought that a catabolite, a piece of broken-down food, acts as a repressor. That is not how it works. Two other things happen, and textbooks often tell only the first.

## A message of hunger

In 1965 Richard Makman and Earl Sutherland found a small molecule in *E. coli* that was known from animals, cyclic AMP. When the cells used glucose, there was little of it. When glucose ran out, there was more [@makman1965]. So cyclic AMP can work as a sign of hunger.

A sign needs a reader. The reader is a protein with two equal chains of 210 amino acids. It has two names, CAP and CRP. We say CAP, and many papers say CRP. When cyclic AMP sits in it, it binds a stretch of DNA beside the *lac* promoter. In 1970 Geoffrey Zubay and co-workers showed in a mixture without living cells that CAP and cyclic AMP *turn up* the making of LacZ [@zubay1970].

This is control by *starting*, the opposite of the repressor. The *lac* promoter is weak by itself, and polymerase seldom stays on it. CAP touches the polymerase and helps to keep it there. It also bends the DNA by about 90 degrees, as a crystal shows [@schultz1991].

So two proteins watch over one promoter. One says "there is lactose", and the other says "there is no glucose". How much is each vote worth? Thomas Kuhlman and co-workers took a strain that could neither make cyclic AMP nor destroy it, and that had no LacY. So they could set both signals by hand. They measured LacZ in growing cells [@kuhlman2007].

| | No IPTG | With IPTG |
| --- | --- | --- |
| No cyclic AMP | 0.02 | 4.8 |
| With cyclic AMP | 0.7 | 1,100 |

The numbers are activities of LacZ in one unit of the laboratory. In the first row the genes are as good as silent, whatever the inducer does.

::: example ex:g2-10-two-votes (What is each vote worth?)
*The inducer.* Without cyclic AMP it brings a factor of $4.8/0.02 = 240$. With cyclic AMP it brings $1100/0.7 = 1571$.

*Cyclic AMP.* Without IPTG it brings $0.7/0.02 = 35$. With IPTG it brings $1100/4.8 = 229$.

*Both.* From the lowest box to the highest the factor is $1100/0.02 = 55000$. If the two votes did not help each other, you would expect $240 \times 35 = 8400$. The measured factor is more than six times as large, so the two signals help each other.
:::

## The door is shut

For years this story of hunger was taken as the whole reason why glucose goes first. It can be tested. If low cyclic AMP is the reason, then cells on glucose must have less of it than cells on lactose. And cells that get cyclic AMP from outside must open the genes for lactose in spite of the glucose.

::: evidence ev:g2-10-is-it-cyclic-amp (Is it cyclic AMP that keeps the genes shut?)
*Question.* Does glucose close the *lac* genes by lowering cyclic AMP and CAP, or by keeping the inducer out?

*Method.* Toshifumi Inada, Keiko Kimata and Hiroji Aiba grew *E. coli* on glucose and lactose. They measured cyclic AMP, CAP and the *lac* message in both phases of growth [@inada1996].

*Control.* They used cells with a CAP that works without cyclic AMP, so that low cyclic AMP could not turn it off. And they used cells without repressor, or with IPTG, which does not need the door of lactose.

*Result.* In the lactose phase cyclic AMP and CAP were no higher than in the glucose phase. Cyclic AMP rose for a short time, in the pause between. Glucose still held the genes down in cells with the CAP that needs no cyclic AMP. It lost its hold when the repressor was gone or when IPTG was there.

*Rules out.* That low cyclic AMP is the main reason why the genes stay closed while glucose is there.

*Open.* When the authors added cyclic AMP, the pause went away. So cyclic AMP has a part in the change-over. And strains and foods differ, so the shares may be others elsewhere.
:::

What does the work, then? It is the door. *E. coli* takes glucose in through a relay of proteins that hang a phosphate group on the sugar as it passes. One runner of the relay has the short name IIA. When glucose streams in, IIA gives its phosphate away and stands there bare. Bare IIA binds to LacY from inside and stops it. So lactose stays out, no allolactose is made, and the repressor stays where it is [@kimata1997; @gorke2008]. This is called *inducer exclusion*, and @fig:g2-10-glucose-effect shows it.

A year later Kimata and co-workers tested the door itself. They removed IIA, or they gave the cell far more LacY than IIA can block. Both times glucose lost most of its effect on the *lac* genes [@kimata1997]. IIA also ties the two stories together. *With* its phosphate, as it stands when glucose is gone, it helps to switch on the enzyme that makes cyclic AMP [@gorke2008].

::: figure fig:g2-10-glucose-effect {fig=g2-10-glucose-effect width=1 alt="Two cells side by side. Left, with glucose: glucose enters by its own gate, the protein IIA is bare and plugs the gate of lactose, lactose stays outside, and the repressor sits on the DNA with a dashed arrow. Right, no glucose: IIA carries a phosphate, the gate is open, lactose enters, the repressor is off, CAP with cyclic AMP sits beside the promoter, and a full arrow leads into the genes."}
Why glucose goes first. Left, bare IIA stops the carrier of lactose, so no inducer is made. Right, IIA carries its phosphate P, the carrier works, and CAP with cyclic AMP helps the polymerase. This is a drawing.
:::

Remember the order. In a flask with both sugars, glucose keeps the *lac* genes closed mainly by keeping the inducer out. CAP decides how strongly the genes are read once the repressor is off, and many other genes for food listen to it too.

::: simulation sim:g2-10-lac (Which cells make LacZ?) {sim=lac}
The program `lac` has the rules of this chapter in it, and no table of answers. It asks whether there is an inducer in the cell, whether a repressor holds the operator, and whether CAP helps. Then it prints *off*, *low* or *high* for 14 genotypes in 6 flasks, and writes them to `sims/G2/lac/out/`. The first eight rows are the lines 1 to 8 of @sec:two-copies-tell-what-can-travel. The healthy cell is *high* on lactose and *off* on glucose with lactose. The program also goes through all partial diploids that its letters can write. In 512 of them one repressor gene is broken and one is healthy, and all 512 do the same as with two healthy genes. In 540 of them a changed operator lies beside a working *lacZ*, and all 540 are *high* whenever there is no glucose.

*What it leaves out.* The three levels are words and no amounts. A real gene that is *off* still leaks a little, and without this leak no lactose could ever start it. The program knows no time, so it has no pause between two sugars. And glucose has two effects here, as in many textbooks. In the cells of Inada and co-workers it lost its hold when the repressor was gone [@inada1996].

*What to change.* In the folder `sims`, run `go run ./G2/lac -genes "I- O+ Z+ / I+ O+ Z-"`. For each flask you see who is there and what is read on each DNA. Then run it with `-glucose door`, where glucose only keeps lactose out, and with `-glucose cap`, where it only takes away the help of CAP. Compare the lines 1 and 2 on glucose with lactose. Which of the two runs agrees with @ev:g2-10-is-it-cyclic-amp?
:::

::: check chk:g2-10-broken-repressor-on-glucose
A mutant without repressor grows on glucose and lactose together. Does it make LacZ in the first phase? Does it still have a long pause?
:::

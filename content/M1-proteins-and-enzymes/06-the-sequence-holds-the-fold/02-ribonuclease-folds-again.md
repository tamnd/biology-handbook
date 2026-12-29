---
title: Ribonuclease folds again
---

In the 1940s a meat company, Armour, did science a good turn. It purified one kilogram of a single enzyme from the pancreas of cattle, and it offered samples at a low price to anyone who wanted to study them [@wikirnase]. The enzyme was ribonuclease A. In the gut of a cow it cuts the RNA of the food. It has only 124 amino acids and a molar mass of about \qty{13700}{g/mol}, and it stands a good deal of heat. Its work is easy to measure: give it RNA and see how fast the RNA falls to pieces. @fig:m1-06-ribonuclease shows its shape.

::: figure fig:m1-06-ribonuclease {fig=m1-06-ribonuclease width=1 alt="Left: a ribbon drawing of ribonuclease A with three helices and a bent sheet of strands, and four short bars that join parts of the chain. Its two ends are marked N and C. Right: the same chain as one straight upright line from 1 to 124. Four arcs join the numbers 26 and 84, 40 and 95, 58 and 110, and 65 and 72."}
Ribonuclease A of cattle. Left: a drawing from the coordinates of entry 7RSA in the Protein Data Bank [@wlodawer1988]. The four bars are its bridges of sulfur. Right: the same chain pulled straight. An arc joins the two links that a bridge ties together.
:::

## Four bridges of sulfur

The four bars in the drawing are covalent bonds, and they do not run along the chain but across it. They come from the amino acid cysteine, whose side chain ends in a [[thiol-group|thiol group]], $\mathrm{-SH}$.

When two such groups lie side by side, an oxidising agent such as the oxygen of the air can take the two hydrogen atoms away. The two sulfur atoms then join:

$$ \mathrm{R{-}SH} + \mathrm{HS{-}R'} \rightarrow \mathrm{R{-}S{-}S{-}R'} + 2\,\mathrm{H^+} + 2\,e^-. $$

This is a [[redox-reaction|redox reaction]]: the sulfur loses electrons, and something else must take them. A small thiol in excess runs it backwards and cuts the bridge.

::: definition def:m1-06-disulfide-bond (Disulfide bond) {lean="none: a term of chemistry"}
A **disulfide bond** is a covalent bond between two sulfur atoms, each from the side chain of a cysteine. It ties two places of a chain together, or two chains to each other. People also call it a disulfide bridge.
:::

Ribonuclease has eight cysteines and four bridges. In how many ways could they pair up? The first cysteine has a choice of 7 partners. The next one that is still free has 5, the next has 3, and the last two have no choice. That makes $7 \times 5 \times 3 \times 1 = 105$ ways. In the native protein only one of the 105 is found: 26 with 84, 40 with 95, 58 with 110, and 65 with 72 [@uniprotrnas1]. **Who does the pairing?**

## Open it, and let it close

Christian Anfinsen and co-workers at the National Institutes of Health in Bethesda asked the chain itself. @fig:m1-06-anfinsen-strip shows the four states that matter.

::: figure fig:m1-06-anfinsen-strip {fig=m1-06-anfinsen-strip width=1 alt="Four panels. Panel a: the chain of ribonuclease in its folded course with four bridges, marked 100 percent. Panel b: the chain as an open thread with eight dots and no bridge, marked 0 percent. Panel c: the folded course with the same four bridges as in panel a, marked about 95 percent. Panel d: a tangled thread with four bridges in other places than in panel a, marked about 1 percent."}
The chain of ribonuclease in four states, with its activity as an enzyme. The folded course in (a) and (c) is drawn from entry 7RSA. The threads in (b) and (d) are drawn freely. Dots are cysteines, and bars are bridges.
:::

::: evidence ev:m1-06-anfinsen (Can the chain find its shape without help?)
*Question.* Does a protein need a template or a part of the cell to take its native shape, or is the chain enough?

*Method.* Anfinsen and co-workers put ribonuclease into strong urea, which loosens the fold, together with a small thiol, which cuts the four bridges. The enzyme lost all its activity, and its chain behaved like a loose thread. Then they removed both the urea and the thiol and let the oxygen of the air close bridges again [@anfinsen1961; @anfinsen1973]. A second tube got the air while the urea was still there [@haber1962].

*Control.* There were two. Ribonuclease that was never opened gave the value for 100 percent. The tube that closed its bridges in urea had the same chain, the same eight cysteines and the same air, but its fold was kept loose.

*Result.* Without urea the chains folded within about 20 hours, and about 95 percent of the change was undone, by several measures: activity, the way the protein turns polarised light, and others. In urea the bridges closed too, but almost at random, and the product had about 1 percent of the activity [@mullane2020].

*Rules out.* A template, because there was none. It also rules out that the bridges choose the fold. When the weak forces were switched off by urea, the bridges closed in the wrong places. The weak forces choose first, and the bridges fasten what they have chosen.

*Open.* The enzyme had been folded once before, in the cow. Could some small part of the chain have stayed in shape and served as a seed?
:::

Compare the 1 percent with the 105 ways. By luck, one chain in 105 should come out right. That is 0.95 percent.

Then they did a second thing. They took the scrambled protein from the urea, with its wrong bridges, put it in clean water and added a *trace* of the thiol. A trace cannot cut all bridges. It opens one here and one there and lets them close again. With time the wrong bridges were traded for right ones, and the scrambled protein turned back into active ribonuclease [@haber1962]. Each time that a bridge opened, the chain could move to a shape of lower [[gibbs-free-energy|free energy]], and it stayed longest in the lowest one.

## The chain made by hand

One doubt was left open: the seed. It fell in 1969. Bernd Gutte and Robert Merrifield built the chain of 124 amino acids from the first link to the last with chemistry and no cow [@gutte1969]. The chain had never been in a cell. It closed its bridges and cut RNA. The first product was impure. Two years later a cleaned one had 78 percent of the activity of the enzyme from cattle [@gutte1971].

::: principle prin:m1-06-sequence-fold (The sequence holds the fold) {scope="small proteins in thin solution, at a temperature, pH and salt like those in which they work; the folded shape is taken as the state of lowest free energy" evidence=ev:m1-06-anfinsen}
The native shape of a small protein is set by its sequence of amino acids, together with the water, the salt and the temperature around it. No template is needed.
:::

For this work Anfinsen received half of the Nobel Prize in Chemistry in 1972. The other half went to Stanford Moore and William Stein for their work on the same enzyme [@anfinsenbiography].

## Where the principle ends

- *Some proteins have been cut since they folded.* Insulin is made as one longer chain. It folds and closes its bridges, and then a middle piece is cut out. The two chains that are left do not carry the whole of the first sequence [@nelson2021].
- *Some chains need their neighbours to stay away.* The chains of an egg have their sequence, and they do not fold back, because they meet each other first.
- *Some sequences have no single shape.* Many proteins of our cells have long parts that stay loose in water, and some of them fold only when they meet a partner [@wright2015b].
- *Some sequences have two.* In a few known proteins the same chain changes between two different folds, and temperature is one of the things that shift it [@liwang2025].

In each case the sequence still settles which shapes the chain takes under which conditions.

::: check chk:m1-06-what-if-template
Suppose that a protein could fold only on a template in the cell. What would Anfinsen have measured in the tube of panel (c)?
:::

::: check chk:m1-06-trace-of-thiol
Why did they add only a trace of thiol to the scrambled protein? What would happen with none, and what with a great deal?
:::

::: check chk:m1-06-urea-control
A student says: "The tube with urea and air shows only that urea destroys the enzyme." Which observation speaks against this?
:::

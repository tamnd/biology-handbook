---
title: Not dilute water
---

A chemist who studies an enzyme dissolves it in a tube of buffer. The enzyme sits at perhaps 1 to \qty{10}{g/L}, a clear liquid you could read print through. It is easy to think the inside of a cell is the same, only smaller: a watery bag with a few molecules adrift in it. The measurement of Zimmerman and Trach shows the opposite. The macromolecules inside *E. coli*, the proteins and nucleic acids together, come to \qty{300}{} to \qty{400}{g/L} [@zimmerman1991]. That is a hundred times the broth in the tube, and as thick as a strong jelly.

::: figure fig:f1-06-concentration {fig=f1-06-concentration width=0.85 alt="A chart with a logarithmic axis of concentration in grams per litre, marked at 1, 10, 100 and 1000. Two horizontal bars. The upper bar, a laboratory test tube, runs from 1 to 10 grams per litre. The lower bar, the inside of a cell, runs from about 100 to 400 grams per litre and is drawn thick and dark. The gap between the two bars is about a hundredfold, which shows the inside of a cell is far more concentrated than the solutions a laboratory uses."}
The concentration of macromolecules in a laboratory tube and inside a cell, on an axis that climbs by factors of ten. The cell holds its large molecules about a hundred times more concentrated than a usual laboratory solution. Cell values from [@zimmerman1991].
:::

Where does the number come from? It is not one reading but a sum. You take the dry mass of a cell, which is about \qty{0.3}{pg} for one *E. coli*, split it into protein, RNA and DNA, and divide each by the volume of the cell, about \qty{1}{\micro m^3} [@milo2015]. Protein is the largest share, at about \qty{200}{g/L} on its own; RNA, most of it in the ribosomes, adds most of the rest. The honest answer is a range, not a single figure, because the water content and the volume both shift as a cell grows. Written as an [[honest-range]], the macromolecule concentration of a growing cell is about \qty{200}{} to \qty{400}{g/L}.

::: evidence ev:f1-06-concentration (How concentrated are the macromolecules inside a cell?)
*Question.* What is the total concentration of protein and RNA inside a living bacterium, measured rather than guessed?

*Method.* Zimmerman and Trach grew *E. coli*, measured the mass of protein, RNA and DNA in a known number of cells, and measured the volume of water inside those cells. They divided each mass by the cell volume to get a concentration [@zimmerman1991].

*Control.* They measured the cell volume by two means, and they separated the water inside the cells from the water around them, so that the concentration was for the inside of the cell and not the whole suspension.

*Result.* The protein and RNA together came to about \qty{300}{} to \qty{400}{g/L}, filling a fifth to a third of the cell volume. This is one to two orders of magnitude above the solutions used to study the same molecules in a tube.

*Rules out.* It rules out the picture of the cytoplasm as dilute water with a little dissolved in it. The inside of a cell is a concentrated mixture.

*Open.* The exact figure shifts with the growth rate and the kind of cell, so the measurement gives a range for a condition, not one fixed number for all cells.
:::

The concentration by mass is only half the picture. By count, the small molecules win easily. One short estimate shows the gap, and it uses the same tool as [[molecules-per-cell>]] in Chapter 5: a concentration times the Avogadro constant gives a number in each litre.

::: estimate est:f1-06-water-per-protein (How many water molecules surround one protein?)
A cell is about 70 percent water, so the water is about \qty{700}{g/L}. One mole of water is \qty{18}{g}, so the number of water molecules in a litre is
$$ n_\mathrm{w} = \frac{\qty{700}{g/L}}{\qty{18}{g/mol}} \times \qty{6.0e23}{1/mol} \approx \qty{2.3e25}{1/L}. $$
The protein is about \qty{200}{g/L}, and a bacterial protein averages about \qty{30000}{g/mol}, so
$$ n_\mathrm{p} = \frac{\qty{200}{g/L}}{\qty{30000}{g/mol}} \times \qty{6.0e23}{1/mol} \approx \qty{4e21}{1/L}. $$
The ratio of the two counts is
$$ \frac{n_\mathrm{w}}{n_\mathrm{p}} \approx \frac{\qty{2.3e25}{1/L}}{\qty{4e21}{1/L}} \approx \qty{6e3}{}. $$
About six thousand water molecules for every protein, a few thousand either way. By count the water dwarfs the protein, but each protein is huge, so by mass the two are close. This is why a cell is both mostly water and tightly crowded at once: the two statements count different things.
:::

So two true sentences sit side by side. Counted one by one, the cell is almost all water. Weighed, or measured by the room it takes, the cell is a dense crowd of large molecules. The next section turns the concentration into the share of the volume the crowd fills, and that share is the thing that changes how a cell works.

::: check chk:f1-06-tube-vs-cell
A chemist studies an enzyme at \qty{5}{g/L} in a tube. Inside a cell the macromolecules are at about \qty{350}{g/L}. About how many times more concentrated is the cell, and why does this matter for a reaction the chemist times in the tube?
:::

::: check chk:f1-06-both-true
"A cell is mostly water." "A cell is a dense crowd of molecules." Using @est:f1-06-water-per-protein, explain how both sentences can be true at once.
:::

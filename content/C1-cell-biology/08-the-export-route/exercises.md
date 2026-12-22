---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write the numbers with their units, and ask of each result: can this be true of a living cell?

::: exercise exr:floats-out {level=1 kind=context}
A friend says: "Insulin is small, so it just slips out through the skin of the cell." Answer in three sentences. Say what is wrong, say how insulin really leaves, and name the step at which it finally crosses the cell membrane.
:::

::: exercise exr:name-stations {level=1 kind=context}
Name the four stations of the export route in order, from where insulin is made to where it leaves the cell. Beside each, write in a few words what happens to the insulin there.
:::

::: exercise exr:count-pieces {level=1 kind=computation}
The ribosome makes preproinsulin, 110 amino acids. The signal piece is 24 amino acids, and the C part is 31.

1. How many amino acids are in proinsulin, after the signal piece is cut?
2. The finished hormone is the A part, 21 amino acids, and the B part, 30. How many amino acids is that? It is fewer than proinsulin minus the C part. Suggest where the missing few went.
3. What share of the chain that the ribosome made reaches the blood as hormone?
:::

::: exercise exr:travel-time {level=1 kind=computation}
A beta cell is a ball \qty{10}{\micro m} across. A protein in the cytosol has $D = \qty{10}{\micro m^2/s}$. Use $t = L^2/(2D)$.

1. How long would the protein take to diffuse across the cell?
2. The real journey from the endoplasmic reticulum to a grain takes about \qty{2}{h}. By what factor is the real journey longer than the diffusion time?
3. In one sentence, say what the extra time is spent on.
:::

::: exercise exr:grain-volume {level=2 kind=computation}
Treat an insulin storage grain as a ball \qty{250}{nm} across, and its dense core as a ball \qty{200}{nm} across.

1. Calculate the volume of the whole grain and of the core.
2. What share of the grain's volume is the dense core?
3. The space between the core and the grain membrane holds the C-peptide and fluid. Does your answer fit the picture of a grain that is mostly a solid crystal with a thin shell of fluid?
:::

::: exercise exr:grains-per-cell {level=2 kind=estimation}
A beta cell holds about \qty{10000}{} insulin grains, and each grain holds about 60,000 insulin molecules.

1. About how many insulin molecules does the cell hold in store?
2. After a meal the cell releases about \qty{1e7}{} molecules. What share of its store is that?
3. Say why a cell that must answer within a minute keeps a store, rather than making the hormone fresh for each meal. Use one number from Chapter 2 or from this chapter.
:::

::: exercise exr:copii-vs-granule {level=2 kind=computation}
A COPII transport vesicle is about \qty{70}{nm} across, and a secretory grain about \qty{250}{nm}.

1. How many times larger across is the grain than the vesicle?
2. By volume, how many COPII vesicles would fill one grain? Treat both as balls.
3. What does the difference in size tell you about the job of each: a carrier for a short hop, or a store?
:::

::: exercise exr:sorting-table {level=2 kind=data}
Here are invented results for a sorting test like @ev:sorting. Each number is the share of a lysosome enzyme that the cell keeps inside, rather than sending out.

| Cell | Mannose-6-phosphate tag added? | Receptor present? | Share kept inside |
| --- | --- | --- | --- |
| A | yes | yes | 90 percent |
| B | yes | no | 12 percent |
| C | no | yes | 10 percent |

1. Which cell is like a normal cell? Which is like a cell in I-cell disease?
2. Compare A and B. What does the pair show about the receptor?
3. Compare A and C. What does the pair show about the tag?
4. A student says cell C keeps little inside because its receptors are broken. Is that the reason? Say why or why not.
:::

::: exercise exr:default-out {level=2 kind=context}
A cell makes a lysosome enzyme, but a fault stops the mannose-6-phosphate tag from being added to this one enzyme. The rest of the cell works.

1. Where does this enzyme end up, and why?
2. The enzyme itself works well. Does the lysosome get the help of this enzyme? Explain.
3. How is this like I-cell disease, and how is it milder?
:::

::: exercise exr:two-secretions {level=2 kind=context}
Sort each protein below into regulated or constitutive secretion, and give your reason in a few words.

1. Insulin from a beta cell.
2. A protein of the mesh around cells, made and sent out at a steady rate.
3. A digestive enzyme stored in a gland cell and released only when food arrives.
:::

::: exercise exr:conversion-clock {level=3 kind=data}
Use the measured times of @ev:the-journey: the Golgi region is reached in about \qty{30}{min}, a grain in about \qty{2}{h}, and the cut from proinsulin to insulin is complete in about \qty{3}{h}.

1. How long does the step from the Golgi region to a grain take, on these numbers?
2. The cut to insulin finishes about an hour after a grain forms. What does this tell you about where the cut is made?
3. A drug slows only the passage through the Golgi stack. Which of the three times would change most, and which least? Say why.
:::

::: exercise exr:hpa-lookup {level=3 kind=data}
Open the Human Protein Atlas, as in @lab:protein-places. Choose three proteins that are not in the lab table: one you expect on the export route, one you expect in the cytosol, and one you are not sure about.

1. Write your prediction for each before you look.
2. Look up the subcellular location of each, and whether it has a signal sequence.
3. For each, say whether the result agrees with the rule that proteins on the route carry a signal sequence. Report any that break the rule, and suggest why they might.
:::

::: exercise exr:misfold-stress {level=3 kind=context}
A change in the insulin gene makes a proinsulin that cannot fold. Trace the chain of events, and say each link aloud.

1. What does the quality check of @prin:quality-check do with this proinsulin?
2. What builds up, and where?
3. Name the cell's alarm that answers a heavy load of unfolded protein, and the volume where you study it.
4. Why might the beta cell make too little insulin as a result, even though the gene is still read?
:::

::: exercise exr:insulin-per-day {level=3 kind=estimation}
A healthy adult secretes roughly 30 units of insulin a day, where one clinical unit is about \qty{35}{\micro g}. The molar mass of insulin is about \qty{5800}{g/mol}.

1. Estimate the number of insulin molecules secreted in a day. Use that one mole is \num{6.0e23} molecules.
2. If one grain holds about 60,000 molecules, how many grains is that in a day?
3. The pancreas has on the order of a million islets, each with a few thousand beta cells. Is the number of grains per cell per day reasonable next to a store of about 10,000 grains? Say what you assume.
:::

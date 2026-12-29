---
title: Rice and the salt tide
---

Ben Tre, a province until 2025, lies between the last arms of the Mekong, with the sea on one side. In a normal year the river pushes the sea back. Early in 2016 it was too weak to push, and about 31 of each 100 hectares of rice in the province were damaged or lost [@thach2023].

A field in slightly salty water looks almost normal. A little more salt, and the plants stand thinner and carry less grain. More still, and nothing is left to harvest. Somewhere on the way lies a limit, and to find it you need a number for the salt.

## A number for salt

Pure water hardly conducts electricity. Dissolved salt is made of ions, which carry charge, so salty water conducts well. People in the field therefore dip a small probe into the water and read its conductivity in decisiemens per metre, dS/m.

| Water | Conductivity |
| --- | --- |
| The clean water of a rice farm in California [@grattan2002] | 0.4 dS/m |
| The river water at which farmers in the delta begin to worry, about 2.6 g of salt in a litre [@thach2023] | 4 dS/m |
| Normal sea water, about 35 g of salt in a kilogram [@boyd2002] | 50 dS/m |

## A field with metal rings

::: evidence ev:l1-03-rice-rings (How much salt can a field of rice take?)
*Question.* From which salinity on does rice give less grain, and how fast does the harvest fall?

*Method.* Stephen Grattan and co-workers set metal rings, like bottomless tubs, into a flooded rice field in California. In 1996 and again in 1997 each ring got water of one of seven salinities, from 0.4 to 10 dS/m, for the whole season. At the end they weighed the grain [@grattan2002].

*Control.* Rings of the same field got the farm's own water of 0.4 dS/m. Each salinity had three or four rings, set out at random in blocks, so that a better corner of the field could not favour one treatment.

*Result.* Up to 1.9 dS/m the harvest stayed about the same. Above this value it fell by 9.1 percent of the best harvest for each further dS/m. At 7.4 dS/m half of the grain was gone.

*Rules out.* The loss was not caused by a dry year or by the soil, because the control rings stood in the same field under the same sky.

*Open.* This was one place and two varieties. Other varieties and other mixtures of salts can shift the numbers. An older guideline, mostly from laboratory work, had put the start of the loss at 3.0 dS/m.
:::

The result has two pieces: a flat part and a falling line. Fill in the table by hand. Start at 100 percent, and take away 9.1 for each step of 1 dS/m above 1.9.

| Salinity (dS/m) | Steps above 1.9 | Harvest, percent of the best |
| --- | --- | --- |
| 1.0 | 0 | 100 |
| 1.9 | 0 | 100 |
| 2.9 | 1 | 90.9 |
| 3.9 | 2 | 81.8 |
| 4.9 | 3 | 72.7 |

Write $C$ for the number of dS/m and $Y$ for the harvest in percent of the best. Above 1.9 the table is the line

$$ Y = 100 - 9.1\,(C - 1.9). $$ {#eq:l1-03-rice-line}

Check it at one end: for $C = 1.9$ the bracket is zero, and you are back on the flat part. @fig:l1-03-rice-yield shows both parts.

::: figure fig:l1-03-rice-yield {fig=l1-03-rice-yield width=0.92 alt="A line chart. Across: salinity of the field water from 0 to 14 decisiemens per metre. Up: grain harvest in percent of the best, from 0 to 100. The line is flat at 100 up to 1.9, then falls straight. A dot marks 50 percent at 7.4. The line is solid up to 10 and dashed from there to zero at 12.9. Small ticks under the line at 0.4 and 10 mark the lowest and the highest salinity that were tested. A note says that sea water is at 50, far to the right."}
The harvest of rice against the salt in its water, as the line that was fitted to the field trial of 1996 and 1997 [@grattan2002]. The dashed part is our own extension beyond the salinities that were tested. Sea water, at 50 dS/m, would lie almost four widths of this chart to the right.
:::

::: example ex:l1-03-rice-loss (Reading the line for the delta)
Take water of 4 dS/m, the value at which farmers begin to worry. If the line of the Californian field held for a field in the delta, the harvest would be $100 - 9.1 \times (4 - 1.9) = 80.9$ percent of the best, so about one fifth of the grain would be lost.

Where does the line reach zero? It must fall by 100 percent, which takes $100/9.1 = 11$ steps of 1 dS/m, so it meets zero at about $1.9 + 11 = 12.9$ dS/m. Compared with sea water this is $12.9/50 = 0.26$, about a quarter of the salt of the sea. This is a rough guess, since the tests stopped at 10 dS/m and the varieties of the delta are others.
:::

## One plant, three limits

The rings showed something else. In water of 3.0 dS/m one third of the young plants were missing after four weeks. A plant that already carries its ear bears such water better, at least for a short time [@grattan2002]. So a limit belongs to a stage of life. The limit that counts for the species is the narrowest gate on the way from seed to seed.

Now put the pieces together. For each condition, such as salt or temperature, an organism has values at which it does well, values at which it only holds on, and values at which it dies. @fig:l1-03-tolerance draws this as three bands, one inside the other.

::: figure fig:l1-03-tolerance {fig=l1-03-tolerance width=0.92 alt="A curve shaped like a hill over an axis that runs from little to much of a condition. Under the curve lie three horizontal bars, one below the other. The shortest says breeds, the longer one says grows, and the longest says stays alive. All three are centred under the top of the hill. To the left and the right of the longest bar stands the word dies."}
A range of tolerance, as a drawing with no numbers. The curve shows how well the organism does. An organism can stay alive under conditions in which it no longer grows, and grow where it no longer breeds. A species can keep a place over the generations only where it breeds.
:::

::: definition def:l1-03-tolerance (Range of tolerance) {lean="none: a term of biology, not a statement of mathematics"}
The **range of tolerance** of an organism for a condition is the set of values of that condition at which it can live, while the other conditions stay as stated.
:::

The last part of the definition matters. A plant that is well watered can bear heat that would kill it in dry soil.

Some organisms have a wide range for one condition and a narrow one for another. Tissue that bears salt has to be built and run, and what goes into it cannot go into grain. You know this from Volume E1 as an [[evolutionary-trade-off]]. The mangrove of the next section shows the price.

::: check chk:l1-03-harvest-at-six
Use @eq:l1-03-rice-line. What harvest do you expect in water of 5.9 dS/m? Which part of the answer comes from the field, and which part would you trust less for a farm in another country?
:::

::: check chk:l1-03-alive-is-not-enough
A gardener in a cool country has a mango tree that has lived for twenty years in the open and has never ripened a fruit. Is the garden inside the range of tolerance of the mango? Could the mango keep this place without the gardener? Use @fig:l1-03-tolerance.
:::

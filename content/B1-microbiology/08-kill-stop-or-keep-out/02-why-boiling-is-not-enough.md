---
title: Why boiling is not enough
---

In the last months of 1876 John Tyndall soaked old hay in warm water in a laboratory in London. He poured off the tea, let it run clear, and boiled it in glass flasks. Broths of meat and turnip had stayed clear after five minutes of boiling. The tea of old hay did not. Some samples went cloudy after an hour of boiling, some after five, and once even after eight [@tyndall1881].

Chapter 2, Microbes come from microbes, tells what was in the hay: dry spores of *Bacillus*. Here we ask two other questions. What do they have that a growing cell does not have? And how do you kill them after all?

## What a spore does with heat

Heat kills because proteins lose their shape. A protein is a folded chain, and its folds are held by many weak bonds, such as hydrogen bonds. Warm water shakes them. When enough of them give way at once, the chain comes open and sticks to other open chains. An egg white in the pan shows it. Water has a part in this: it takes the place of the bonds that held the fold.

Now look into an [[endospore>|endospore]]. Chapter 3, The parts of a bacterium, has drawn one. Its core holds little water. In one kind of spore it was about a third of the mass, and in a growing cell it is about three quarters or more [@coleman2007]. In so dry and crowded a core a protein can hardly open. This is the main reason why a spore stands wet heat [@setlow2006]. Its DNA is covered with small proteins that protect it. The coat round the whole keeps many chemicals out.

When the spore wakes, it takes up water in a few minutes, and its protection is gone. Remember this moment, for Tyndall used it.

## Two lines that say it all

How large is the difference? People have measured $D$ at many temperatures for the harmless *Escherichia coli* K-12, and for spores of *Geobacillus stearothermophilus*. The second is a bacterium that likes heat and that does no harm to people. Its spores are among the toughest that are known, so they serve as a test for steam ovens. @fig:b1-08-heat-lines shows both.

::: figure fig:b1-08-heat-lines {fig=b1-08-heat-lines width=1 alt="A plot of the time that leaves one tenth, on a log scale from a hundredth of a minute to a year, against the temperature from 50 to 140 degrees Celsius. A steep line for growing cells falls from some hours at 50 degrees to a hundredth of a minute at 68. A line for spores lies far to the right and falls less steeply. Parts outside the measured range are dashed. Dotted lines mark milk at 72, boiling water at 100 and the steam oven at 121 degrees."}
The time that leaves one tenth, for growing cells and for spores. Full lines: the range that was measured. Dashed: the same line drawn on, which is a guess. Lines from the published fits for *E. coli* K-12 in broth [@garre2018] and for *Geobacillus* spores in foods [@penalversoto2021].
:::

The scale is by tenths again, now for the *time*. For the cells of K-12, each \qty{4.1}{°C} more makes the time ten times shorter. For the spores it takes \qty{8.7}{°C}.

At \qty{60}{°C} the cells of K-12 have a $D$ of 0.7 minutes. For the spores the line gives more than 50 years at that temperature. At \qty{100}{°C} it gives 692 minutes, and at \qty{121}{°C} about 2.6 minutes.

::: example ex:b1-08-boil-or-steam (Boiling water against hot steam)
A pot holds 1,000 *Geobacillus* spores. You boil it for one hour. How many are left?

At \qty{100}{°C} the line gives a $D$ of \qty{692}{min}. One hour is $60/692 = 0.0867$ of a $D$. The share that lives is $10^{-0.0867} = 0.819$. So about 820 of the 1,000 are still there.

Now the pot stands in steam at \qty{121}{°C} for 15 minutes, with a $D$ of \qty{2.6}{min}. That is $15/2.6 = 5.77$ tenfold steps. The share is $10^{-5.77} = 1.7 \times 10^{-6}$. Of 1,000 spores you expect 0.0017: about one pot in 600 has a living one.

Twenty-one degrees did more than all the hours that you could spend at the stove.
:::

Such lines hold for one strain in one liquid. In the sour nectar of @sec:killing-goes-by-tenths another strain of *E. coli* had a $D$ of half a minute at \qty{65}{°C}. The line for K-12 in broth would give a few seconds. And *Geobacillus* is a champion. Spores of most other kinds die in boiling water in minutes and not in hours.

## Steam under a lid

Water in an open pot boils at about \qty{100}{°C}. More fire makes more steam and no higher temperature. To get further you must close the pot. The steam then presses on the water, and the water boils only when it is hotter. At twice the usual pressure of the air this is at about \qty{121}{°C}.

Charles Chamberland, who worked with Louis Pasteur in Paris, built such an oven for the laboratory in 1879 [@pasteurchamberland]. It is called an *autoclave*, and each hospital has one. A pressure cooker works in the same way.

It is not the pressure that kills. The pressure is there to make the steam hot [@cdcsteam]. Two more things matter. The steam must be wet, because it is water that opens the proteins, and because steam that turns to water on a cool instrument gives up much heat. And the air must leave the oven first, for a pocket of air stays cooler.

How does a hospital know that it worked? A strip with *Geobacillus* spores goes into the oven with the instruments. Afterwards the strip gets food and warmth. If nothing grows, the steam has killed the toughest that people could find [@cdcsteam].

::: definition def:b1-08-sterilisation (Sterilisation) {lean="none: a term for a process and its aim"}
**Sterilisation** is a treatment that kills or takes away all microbes on or in a thing, spores and virus particles too. As killing goes by tenths, no treatment reaches "none" for certain. So for medical instruments the word has a number: after it, the chance that a living microbe is left on one piece must be at most one in a million.
:::

Standards for the makers of medical goods write the rule in this form [@lambert2021]. It is the flask with less than one cell again.

## Tyndall's trick

Tyndall had no steam oven. In January 1877, after one spoiled trial after another, came a thought. A spore stands boiling, but the cell that comes out of it does not. Not all spores wake at the same time. So one should not boil for longer. One should boil *again*.

::: evidence ev:b1-08-hay (Ten minutes at once, or a minute at a time?)
*Question.* Does the length of the boiling count, or how it is spread in time?

*Method.* On 1 February 1877 Tyndall filled 24 glass vessels with tea of hay. Each was brought to the boil for one minute in the morning and one in the evening. The last heating was on the evening of 3 February. In between they stood in a warm room [@tyndall1881].

*Prediction.* If the whole time at the boil decides, a few single minutes must do less than ten minutes on end. If spores die only after they have woken, the single minutes must do more.

*Control.* Vessels with the same tea were boiled once for ten minutes. And was a clear tea perhaps too spoiled by heat to feed anything? Tyndall put living bacteria or hay into clear ones, and they soon went cloudy.

*Result.* Of the 24 vessels, 12 stayed clear. The ones that had boiled for ten minutes were cloudy and covered with scum after two days. In a second trial with the most stubborn hay, nine of ten glass bulbs stayed clear after short heatings that hardly reached the boil. Of four that boiled for ten minutes, none did.

*Rules out.* That the sum of the minutes decides. "Five minutes of discontinuous heating," wrote Tyndall, "can accomplish more than five hours' continuous heating."

*Open.* Half of the first vessels went cloudy too. Some spores had not woken in three days.
:::

@fig:b1-08-hay shows what happens in the two kinds of vessels.

::: figure fig:b1-08-hay {fig=b1-08-hay width=1 alt="Eight round flasks in two rows of four: at the start, heated, hours later, at the end. Both rows begin with rods and ovals, have only ovals after the heating, and some rods again hours later. The upper row was boiled once for ten minutes, and its last flask is dark and full of rods. The lower row is heated for a minute again and again, and its last flask is clear."}
Hay tea with growing cells (rods) and spores (ovals). Heat kills the rods and leaves the ovals. Above, the spores that wake can grow, and the tea goes cloudy. Below, each new heating catches those that woke since the last one. This is a drawing, with the microbes far too large.
:::

This answers your second prediction. The flask with the single minutes is more likely to stay clear, although not every one does.

The trick has its limits. It needs spores that wake. In plain water, with nothing to eat, most of them go on sleeping, and no number of short heatings will reach them.

## What boiling is good for

Is boiling useless, then? In many places people have to boil the water that they drink, and it protects them well. The microbes that make people ill through dirty water are nearly all growing cells, viruses or [[protist>|protists]], without such a dry core. They are dead when the water boils, or before. A few sleeping *Bacillus* spores in the cup do no harm to a healthy person who drinks it.

So boiled water is *safe to drink* and it is *not sterile*. If it stands for a week in a warm kitchen, something may grow in it. For most jobs in life the first is what you need. @sec:clean-sterile-or-safe comes back to this difference.

::: check chk:b1-08-air-pocket
A steam oven is packed so tightly that air stays between two bowls. The gauge shows the right pressure. Why may the bowls not be sterile?
:::

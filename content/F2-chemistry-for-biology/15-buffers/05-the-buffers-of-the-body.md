---
title: The buffers of the body
---

Your body runs its chemistry in a narrow band of pH, and it holds that band with buffers. The fluid inside a cell is held near pH 7.2, mostly by phosphate ions and by the many weak acid and base groups on proteins. The blood is held near pH 7.4, mostly by one conjugate pair: carbonic acid and the hydrogencarbonate ion. This blood buffer is the one we follow, because it does the thing the whole volume has aimed at, and because it works in a way that at first looks impossible.

The pair starts from the carbon dioxide your cells make. You met the chain in Chapter 13. Carbon dioxide dissolves in the blood and reacts with water to carbonic acid, which gives up a hydrogen ion to make the hydrogencarbonate ion [@flowers2019]:
$$ \mathrm{CO_2} + \mathrm{H_2O} \rightleftharpoons \mathrm{H_2CO_3} \rightleftharpoons \mathrm{H^+} + \mathrm{HCO_3^-}. $$
Read the two ends as a conjugate pair. The acid partner is the dissolved carbon dioxide, which stands in for carbonic acid, because almost all of the acid is held as plain carbon dioxide. The base partner is the hydrogencarbonate ion. Together they make the bicarbonate buffer.

::: definition def:f2-15-bicarbonate-buffer (Bicarbonate buffer) {lean="none: a term of chemistry, not a statement of mathematics"}
The **bicarbonate buffer** is the conjugate pair of carbonic acid and the hydrogencarbonate ion that holds the pH of the blood. The dissolved carbon dioxide acts as the weak acid, and the hydrogencarbonate ion $\mathrm{HCO_3^-}$ acts as the conjugate base. The Henderson-Hasselbalch equation for it uses the amount of dissolved carbon dioxide for the acid, which is set by the carbon dioxide pressure in the lungs.
:::

## The pH of blood from two numbers

Write the Henderson-Hasselbalch equation for this pair. The base is the hydrogencarbonate, and the acid is the dissolved carbon dioxide, so
$$ \mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]}, $$
with an apparent $\mathrm{p}K_\mathrm{a}$ of 6.1 for this pair in blood [@flowers2019]. The amount of dissolved carbon dioxide follows the carbon dioxide pressure in the lungs, through Henry's law of Chapter 9. Now put in the figures for healthy blood and find its pH. This is the calculation the whole volume has pointed to.

::: example ex:f2-15-blood-ph (The pH of blood from its carbon dioxide and hydrogencarbonate)
Healthy arterial blood holds hydrogencarbonate at $[\mathrm{HCO_3^-}] = \qty{24}{mmol/L}$ [@milo2015]. The carbon dioxide pressure is about 40 units on the scale physiologists use, and the dissolved carbon dioxide works out at $[\mathrm{CO_2}] = \qty{1.2}{mmol/L}$ [@flowers2019]. The ratio of base to acid is
$$ \frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2}]} = \frac{24}{1.2} = 20. $$
Put this into the equation, with $\log_{10} 20 = 1.30$:
$$ \mathrm{pH} = 6.1 + \log_{10} 20 = 6.1 + 1.30 = 7.40. $$
So the blood sits at pH 7.40, the healthy value. You have calculated the pH of blood from its carbon dioxide and its hydrogencarbonate, which is the milestone of this volume.
:::

## Why an open buffer beats the usual rule

Look again at that ratio. The base is twenty times the acid. By the useful-range rule of @sec:buffer-capacity-and-the-useful-range, a buffer this lopsided should be poor. It sits more than one step above its pKa of 6.1, with little acid in reserve, so an added acid should overwhelm it. In a sealed flask it would. The blood is not a sealed flask. It is an open system, as Chapter 13 set out, and that changes everything.

Two organs feed the pair from outside. The lungs set the acid partner. They blow off carbon dioxide as fast as it builds up, so they hold the dissolved carbon dioxide at a steady, low level. The kidneys set the base partner. They add or remove hydrogencarbonate over hours, holding it near its steady level. Because the lungs top up the acid partner from the air and the kidneys top up the base partner, neither one is ever used up. The buffer cannot be spent. The lopsided ratio, which would cripple a closed buffer, is held open all day by two organs that replace what any added acid or base uses.

::: principle prin:f2-15-open-buffer (An open buffer is far stronger than a closed one) {scope="the bicarbonate buffer of blood, with the lungs and the kidneys holding its two partners"}
A buffer in a sealed container works only within one step of its pKa and only until a partner is used up. A buffer held open, with an outside source that replaces each partner, is not held to that limit. The bicarbonate buffer of blood runs at a ratio far from one, outside the closed-buffer range, yet it defends the pH strongly. The lungs keep replacing the carbon dioxide, and the kidneys keep replacing the hydrogencarbonate. An open partner turns a weak buffer into a strong one.
:::

## Breathing sets the acid

The lungs give a fast and strong control, because they set one partner of the pair minute by minute. @fig:f2-15-bicarbonate-buffer draws it. Breathe fast and hard, with no extra exercise, and you blow off more carbon dioxide than your cells make. The dissolved carbon dioxide, the acid partner, falls. By the equation, a smaller acid raises the ratio of base to acid, so the pH rises: the blood turns less acidic. This answers the second predict question. Fast breathing with no exercise raises the pH of the blood, a state called respiratory alkalosis. Breathe too slowly, or hold your breath, and carbon dioxide builds up, the acid partner rises, and the pH falls. This is why a panicked, over-breathing person may feel dizzy, and why breathing into a paper bag, which returns some carbon dioxide, can settle it.

::: figure fig:f2-15-bicarbonate-buffer {fig=f2-15-bicarbonate-buffer width=1 alt="Two panels. The left panel shows the bicarbonate pair in blood: a tall bar for the base hydrogencarbonate at 24 units and a short bar for the acid dissolved carbon dioxide at 1.2 units, a ratio of 20 to 1, and below it the sum pH equals 6.1 plus the log of 20, which is 7.40. The right panel shows an upright pH scale from 6.8 to 8 with a pointer at 7.4. An upward arrow marked fast breathing, less carbon dioxide points to a higher pH; a downward arrow marked slow breathing, more carbon dioxide points to a lower pH. A note reads the lungs set the acid partner."}
The bicarbonate buffer of blood. Left: the base, hydrogencarbonate, stands at about twenty times the acid, dissolved carbon dioxide, and the Henderson-Hasselbalch equation gives pH 7.40. Right: the lungs set the acid partner by how much carbon dioxide they remove. Fast breathing lowers the carbon dioxide and raises the pH; slow breathing raises the carbon dioxide and lowers the pH. The numbers are for healthy arterial blood.
:::

## Make a buffer in the kitchen

You can show the whole idea of this chapter with food. Baking soda is sodium hydrogencarbonate, a source of the base partner. Vinegar is dilute acetic acid, a weak acid. Mix them in the right amounts and you hold both an acid and its conjugate base in one glass: a buffer. Set it against plain water and add an acid, drop by drop, to each. The water gives way at once; the buffer holds.

::: lab lab:f2-15-kitchen-buffer (A kitchen buffer against a splash of acid) {kind=home kit=kitchen number=1 hazard=1 minutes=30 days=1 replicates=2 people=self organisms="" control="a glass of plain water with the same red cabbage indicator added, which takes the acid with no buffer to resist it"}
*Question.* Does a baking soda and vinegar buffer resist added acid better than plain water does?

*Your prediction.* Write down how many drops of lemon juice you think each glass will take before its colour turns, and why.

::: safety
This lab uses only food and drink: baking soda, vinegar, lemon juice, water and red cabbage. All are safe to handle. Do not drink any glass once the indicator is in it. Never add any cleaning product, bleach or drain cleaner to the glasses, and never mix cleaning products together, because some pairs give off a dangerous gas. Use only the kitchen items named here.
:::

Make a red cabbage indicator by soaking a few chopped leaves in warm water until the water turns dark purple, then pour off the coloured liquid. In one glass, stir a teaspoon of baking soda into half a cup of water. Then add vinegar a little at a time until the fizzing nearly stops. This is your buffer, which holds hydrogencarbonate and carbonic acid together. In a second glass, put the same volume of plain water as a control. Add a little indicator to each, so both show the same starting colour. Now add lemon juice to each glass, drop by drop, counting the drops, and stir after each. Watch the colour. The plain water turns towards pink or red after a few drops. The buffer holds its colour for many more drops, because its hydrogencarbonate takes up the acid, until at last it too is spent and the colour turns.
:::

The buffer and the control start at the same colour. The control shifts after a few drops; the buffer shifts only after many. You are watching buffer capacity run out. The hydrogencarbonate takes up each splash of acid, as in @sec:how-the-pair-holds-the-line, until it is used up, and only then does the pH fall as it did in water from the first drop.

::: check chk:f2-15-blood-ratio
Healthy blood holds hydrogencarbonate at about twenty times the dissolved carbon dioxide, with an apparent pKa of 6.1. Use the Henderson-Hasselbalch equation to find the pH.
:::

::: check chk:f2-15-fast-breathing
You breathe fast and hard with no exercise and blow off extra carbon dioxide. Using the bicarbonate pair, say which partner falls, which way the pH moves, and name the state.
:::

::: check chk:f2-15-why-open
A ratio of 20 to 1 would make a poor buffer in a sealed flask. Why does the bicarbonate buffer of blood work so well at this ratio? Answer in one or two sentences.
:::

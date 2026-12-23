---
title: Notes
---

Notes for the teacher and the curious reader. These add background and point to sources. They are not needed to follow the chapter.

## On the two names

Lawrence Henderson gave the relation between the acidity of blood and the ratio of carbonic acid to hydrogencarbonate in 1908, written in terms of the hydrogen ion concentration [@henderson1908]. The pH scale came the next year, from Soren Sorensen. In 1916 Karl Hasselbalch rewrote the relation with pH on the left and a logarithm on the right, the form used today [@hasselbalch1916]. The equation is the same relation seen two ways: Henderson's hydrogen ions and Hasselbalch's logarithm.

## On the weak acid balance behind the equation

The Henderson-Hasselbalch equation is the acid balance of Chapter 13 and Chapter 14, rearranged. It assumes that the amounts of the weak acid and its conjugate base in the mixture are close to the amounts you weighed out. This holds when both are present in quantity, as in a buffer. Near the ends of a titration, where one partner is scarce, this assumption fails and the full charge balance is needed. The simulation the plan names, *titrate*, solves that full balance; this chapter keeps to the buffer region, where the simple equation is accurate [@flowers2019].

## On the bicarbonate buffer as an open system

The apparent pKa of 6.1 for the carbon dioxide and hydrogencarbonate pair in blood already rolls several steps into one. These are the dissolving of carbon dioxide, its slow reaction with water to carbonic acid, and the loss of the first hydrogen ion [@flowers2019]. The chapter treats the dissolved carbon dioxide as the acid partner, which is the standard clinical form, because carbonic acid itself is a tiny fraction of the total. The strength of the buffer comes from its being open: the lungs hold the carbon dioxide steady and the kidneys hold the hydrogencarbonate steady. A closed buffer at a ratio of 20 to 1 would be weak, but the open system is not, which is the point of @sec:the-buffers-of-the-body. Orders of magnitude for the blood, such as the hydrogencarbonate level and the pH, are gathered in [@milo2015].

## On the numbers for blood

The figures used, $[\mathrm{HCO_3^-}] = \qty{24}{mmol/L}$ and a carbon dioxide pressure near 40 units, are round values for healthy arterial blood [@milo2015]. The dissolved carbon dioxide of $\qty{1.2}{mmol/L}$ follows from the carbon dioxide pressure through its solubility, by Henry's law of Chapter 9 [@flowers2019]. Real blood varies from person to person and from artery to vein, so these are a healthy middle, not a fixed law.

## A note on the simulation

The plan names a simulation, *bloodgas*, the open carbon dioxide buffer, whose check is that a doubled carbon dioxide pressure lowers the pH by $\log_{10} 2$, about 0.30. Exercise @exr:f2-15-blood works this by hand. The simulation is not built here; the chapter leaves `sims: []`. A teacher can show the same result with the kitchen buffer of @lab:f2-15-kitchen-buffer, by adding acid and watching the indicator hold and then give way.

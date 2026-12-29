---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:f7-06-order-at-ph-8 {level=1 kind=context}
Four proteins have these net charges at pH 8: P −3, Q −15, R +6, S −8. They run at pH 8 over beads with positive groups, first with little salt and then with slowly rising salt.

1. In which order do you expect them to leave?
2. What happens to the four on beads with negative groups?
3. Name one reason why the real order may differ.
:::

::: exercise exr:f7-06-count-the-plates {level=1 kind=computation}
A peak stands at 12.0 mL and is 0.6 mL wide at the base. How many plates does the column have for this protein? What is the standard deviation of the peak? A year later the peak is 1.2 mL wide at the same place. How many plates are left, and what may have happened?
:::

::: exercise exr:f7-06-resolution-by-hand {level=1 kind=computation}
Three pairs of peaks, all with made-up numbers. Calculate the resolution of each, and put them in order.

1. Tops at 8.0 and 9.0 mL, widths 0.9 and 1.1 mL.
2. Tops at 30.0 and 33.0 mL, widths 3.8 and 4.2 mL.
3. Tops at 2.0 and 2.3 mL, widths 0.1 and 0.1 mL.
:::

::: exercise exr:f7-06-nine-hundred-steps {level=2 kind=computation}
Go on with the race of @ex:f7-06-small-stops. After 900 steps, where do the two crowds stand on average, and what are their standard deviations? Take four standard deviations as the base width and calculate the resolution. How many steps did the race need for a resolution of about 1?
:::

::: exercise exr:f7-06-read-the-line {level=2 kind=computation}
Use the line $V = 40.44 - 6.623 \log_{10} M$ of @sec:the-small-ones-come-last.

1. A protein leaves at 12.5 mL. What mass does the line give?
2. Another leaves at 7.0 mL. Why should you not report the 112,000 that the line gives?
3. One chain of a protein has a mass of 30,000. Where do you expect one chain, and where a round pair?
:::

::: exercise exr:f7-06-length-and-time {level=2 kind=derivation}
Two peaks have a resolution of 0.6 on a column of 10 cm. Show with @prop:f7-06-root-of-length how long the column must be for a resolution of 1.5. By what factor do the time and the width of each peak grow? By what factor does the height of the peak fall, and why?
:::

::: exercise exr:f7-06-rings-at-each-ph {level=2 kind=computation}
Take 6.5 for the pH at which half of the histidine rings carry a proton, and suppose that the rings do not feel each other.

1. What share of the rings is free at pH 7, at pH 6.5 and at pH 6?
2. What is the chance at each of these that all six rings of a tail are free?
3. A colleague loads a tagged protein at pH 6 and finds it in the first peak. What do you say?
:::

::: exercise exr:f7-06-wash-time {level=2 kind=estimation}
A column carries hooks at 2 mmol/L. The protein holds them with a dissociation constant of 20 µmol/L. The liquid in the column has a volume of 1 mL, and 1 mL runs through each minute.

1. After how many millilitres of washing does the protein leave by itself?
2. How long does that take? Is a wash of 10 mL safe?
3. Free hooks are now added at 10 mmol/L. Treat the protein as if its dissociation constant were larger by the factor $1 + 10/0.02$. After how many millilitres does it leave?
:::

::: exercise exr:f7-06-ink-table {level=2 kind=data}
A class measured the distance ratio of a blue ink on five strips in each group, an example with made-up numbers.

| Group | Ratios |
| --- | --- |
| short run | 0.62, 0.60, 0.64, 0.61, 0.63 |
| long run | 0.61, 0.63, 0.60, 0.62, 0.64 |
| long run, thick spot | 0.55, 0.49, 0.58, 0.52, 0.56 |

1. Calculate the mean and the standard deviation of each group.
2. What do you conclude about the length of the run, and what about the thick spot?
3. Why does a thick spot give a different ratio?
:::

::: exercise exr:f7-06-ten-proteins {level=2 kind=data}
In the study of @ev:f7-06-tail-changes four of ten proteins were more stable without the tail, two were more stable with it, and four showed no clear difference.

1. Suppose that a change goes either way with equal chance. How likely is it that at least four of the six changed ones are more stable without the tail?
2. May you write: "A tail of histidines makes proteins less stable"?
3. Which sentence do the ten proteins support?
:::

::: exercise exr:f7-06-read-the-film {level=2 kind=data}
Look at @fig:f7-06-three-moments, with the numbers of @ex:f7-06-salt-at-the-peak.

1. The grey peak stands at 20.5 mL. How much salt was in the liquid that left the column at that moment?
2. In panel 1 the detector has shown only one protein. What would a reader conclude who stops there?
3. How would the chart change if the salt jumped to 400 mmol/L at 6 mL?
:::

::: exercise exr:f7-06-a-figure-to-judge {level=2 kind=context}
A paper shows one chromatogram of a size column. The axis starts at 9 mL. One peak at 11.5 mL is named "enzyme E, 23 kDa". The text says: "E is pure and works as a single chain." The gene gives a mass of 23,000. The methods section says that the column was calibrated by its maker.

1. What was measured?
2. Which control supports the claim, and which two are missing?
3. What else could a peak at 11.5 mL be?
:::

::: exercise exr:f7-06-where-the-lines-meet {level=3 kind=derivation}
Show that the width at the base, found with the two straight lines, is four standard deviations for a bell curve $y = e^{-x^2/2}$, where $x$ counts standard deviations from the top.
:::

::: exercise exr:f7-06-unequal-peaks {level=3 kind=computation}
A rare protein stands beside a common one, with ten times as much of the common one. Both peaks have the same width. The chemist cuts in the middle.

1. How large is the share of the common protein in the rare one's half at a resolution of 1.0?
2. And at 1.5?
3. A textbook says that a resolution of 1.5 is enough. Write a better sentence.
:::

::: exercise exr:f7-06-leave-one-out {level=3 kind=data}
The table in @sec:the-small-ones-come-last has five known proteins.

1. Leave out carbonic anhydrase. Draw the line through the other four, and read the mass of carbonic anhydrase from it.
2. Do the same with ovotransferrin.
3. Compare the two errors. What does the difference teach about known samples?
:::

---
title: Two kinds of spread
---

Measure the length of ten leaves from one tree, and the ten numbers scatter. Some leaves are short, some long, and the standard deviation from Chapter 7 says how far, on the whole, a single leaf sits from the mean. Now measure a thousand leaves. The single leaves scatter by the same amount as before. A tree with varied leaves has varied leaves whether you pick ten or a thousand, so the standard deviation stays about the same. A larger sample pins the standard deviation down more firmly, but it does not make it smaller. This is the first spread, the spread of the data, and it is a fact about the leaves.

There is a second spread, and it is not about the leaves at all. It is about your mean. Your sample of ten gave a mean of \qty{6.2}{cm}. Had you walked round the tree and picked a different ten, you would have got a different mean, perhaps \qty{5.9}{cm} or \qty{6.4}{cm}. The mean jumps about from one sample to the next, and the amount it jumps is the second spread, the spread of the mean. It is this spread, and not the first, that says how sure you are of the true mean.

Here is the part that does the work. The spread of the mean shrinks as the sample grows, while the spread of the data does not. A mean of a thousand leaves jumps about far less from sample to sample than a mean of ten, because the highs and lows among the thousand cancel out and leave a steadier middle. @fig:f4-08-two-spreads sets the two side by side: the wide spread of single leaves, the same at any sample size, and the narrow spread of the mean, which tightens as the sample grows.

::: figure fig:f4-08-two-spreads {fig=f4-08-two-spreads width=0.85 alt="Three rows over one shared horizontal scale of leaf length, all centred on the true mean. The top row is a wide scatter of single leaf lengths, labelled single leaves, the spread does not change with sample size. The middle row is a narrower cluster of dots, each dot a mean of ten leaves, labelled means of ten. The bottom row is a tight cluster, each dot a mean of a hundred leaves, labelled means of a hundred. An arrow down the side reads the mean settles as the sample grows, while the single leaves scatter the same as ever."}
The two spreads on one scale. Single leaves scatter by the same amount whatever the sample size, so the standard deviation does not shrink. The mean of a sample scatters less, and less again for a larger sample, so your guess at the true mean gets better as the sample grows.
:::

Why does the mean settle while the leaves do not? Think of the mean as a tug of war. Each leaf pulls the mean towards its own length. In a sample of ten, one unusually long leaf pulls hard, and the mean lurches towards it. In a sample of a thousand, that same long leaf is one voice among a thousand, and a short leaf somewhere else pulls back, so the mean barely moves. The more leaves you average, the more the odd ones cancel, and the closer the sample mean sits to the true mean. The spread of the mean is small exactly because averaging smooths the bumps.

::: check chk:f4-08-which-shrinks
A botanist measures the height of 20 oak saplings, then of 500 oak saplings in the same wood. For each of the two quantities below, say whether it is about the same in the two samples or smaller in the larger sample: (a) the standard deviation of the sapling heights; (b) how far the sample mean is likely to sit from the true mean height of all the saplings.
:::

This split matters because the two spreads answer different questions. If a reader asks how much oak saplings vary, the answer is the standard deviation, and it does not depend on how many you measured. If a reader asks how sure you are of the mean height, the answer is the second spread, and it depends a great deal on how many you measured. A study of 500 saplings is no better than a study of 20 at telling you how much saplings vary, but it is far better at telling you the mean. Keep asking which question is on the table, because the same data answer both, with different numbers.

::: example ex:f4-08-two-questions (One sample, two answers)
A sample of 25 fish has a mean mass of \qty{40}{g} and a standard deviation of \qty{10}{g}. To the question how much do these fish vary in mass, the answer is the standard deviation, about \qty{10}{g}, and it would be about \qty{10}{g} in a sample of 2500 fish too. To the question how sure are you of the mean mass, the answer is the spread of the mean, which the next section works out as \qty{2}{g} for this sample and would be only \qty{0.2}{g} for the sample of 2500. Same fish, same spread of masses, but a far tighter hold on the mean once the sample is large.
:::

The next section gives the second spread its name and a formula. It is called the standard error, and it is built from the standard deviation and the sample size in one short step.

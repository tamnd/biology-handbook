---
title: Reading one figure backwards
---

A paper is often read from the front. You see the title, the figures and the bold sentence of the abstract, and you take the result. The small print sits at the back and in the legends, where few people go. To read a figure backwards is to start there, at the small print, and to work forward to the claim. You meet each choice before the conclusion it was made to support.

::: definition def:f7-16-methods-section (The methods section) {lean="none: a term of laboratory practice"}
The **methods section** is the part of a paper that says what was done. It names the cells or the strain, the materials, the steps, the number of repeats, and how the numbers were worked out. A reader uses it to judge whether the result follows. It is often the least read part and the one that settles the most.
:::

Go back to @fig:f7-16-opening-plate and read its legend one line at a time. Do not rush to the dots.

## One line at a time

*"X divided by Pgk1, mean at 25 °C set to 1."* The height of a dot is not an amount of protein X. It is a ratio: the band of X over the band of [[loading-control|the loading control]] Pgk1, in the same lane. You met this division in Chapter 2. It mends one fault, unequal loading, and it brings a rule with it. A ratio can climb because the top rises or because the bottom falls. If the cells make less Pgk1 at 37 °C, the ratio of X would rise with no change in X at all. The legend does not say that Pgk1 stays level under warmth. You would have to check.

*"n = 3 cultures give each mean."* Three is better than one. But the word "cultures" has to be read with care. Three tubes drawn from one warm flask tell you how much the filling and the blotting differ, and no more. Three flasks, warmed on their own from separate starts, tell you how much warm cultures differ in general. Only the second kind lets the claim reach past this one flask. The legend writes "n = 3 cultures", and you cannot see from the figure which kind they were. You would have to ask.

*"Bars are standard deviations."* A [[standard-deviation|standard deviation]] shows the spread of the three cultures. A [[standard-error|standard error]], which is smaller, shows how well the mean is pinned down. The two are easy to confuse, and a figure with narrow bars looks firmer than one with wide bars. Here the legend names the standard deviation, so the bars show the spread. Had it named the standard error, the same spread would draw as a shorter bar, by a factor of the square root of the number of cultures, which is about 1.7 for three. A reader who took such a short standard-error bar for a standard deviation would judge the spread of the cultures smaller than it is, and the mean better pinned down than it is.

*"A representative blot is shown."* The word *representative* means that somebody looked at several blots and picked one. You cannot see the others. If one blot in four had been chosen because it showed the effect best, the figure would look the same. The legend does not say how many blots there were, or how the one was chosen. This answers the first Predict question: "representative" tells you neither the count nor the rule of choice.

## The four questions, from the back

In Chapter 1 you learned four questions to ask of any number. They are the frame for reading backwards. Ask them in order, starting from the legend and the methods, and only then look at the claim.

- *What was measured?* Here, the ratio of two bands, with the mean at 25 °C set to 1.
- *What must be true for the claim to follow?* That the same amount was loaded in each lane, that Pgk1 does not itself answer to warmth, and that the three cultures were separate.
- *How could it go wrong?* Pgk1 could fall under warmth. The three could share one flask. The chosen blot could be the best of many.
- *What would I ask to see?* The loading control's own behaviour, the number of flasks, and the blots that were left out.

Nothing here says the result is false. Hsp104, the real protein behind our example, is a heat-shock protein and is made in larger amount when yeast is warmed. Yolanda Sanchez and Susan Lindquist showed that yeast needs it to survive a later, stronger heat: they took the gene away and the cells lost that tolerance, and putting it back restored it [@sanchez1990]. Reading backwards does not overturn the claim. It tells you how far the one figure can carry it, and where you would have to look for more.

::: check chk:f7-16-backwards
A figure shows a bar twice as high in a treated group as in a control. Its legend reads: "Mean of n = 3, error bars standard error, one representative experiment." Name one thing you learn and two things you still cannot tell.
:::

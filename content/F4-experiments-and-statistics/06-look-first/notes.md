---
title: Notes
---

## Talk about it

1. The habit of looking first sounds too plain to need teaching, yet it is the step most often skipped. Why do you think so many reports still show a bar of group means with no sight of the points? Who is the bar easy for, the writer or the reader?
2. The median holds steady when a far value moves, and the mean does not. Is that steadiness always what you want? Think of a case where the far value is the interesting part, such as the one patient who recovered, and say whether you would still lean on the median there.
3. A far value is a point that sits apart from the rest, and the chapter says to check it before trusting a summary. When is a far value a mistake to drop, and when is it a true measurement that the summary should keep? How would you tell the two apart?

One thing to try with a friend: each of you writes down a set of ten numbers with a mean of twenty, in secret, then you swap only the means and try to guess each other's shape. You will guess wrong, which is the lesson. Then show the strip plots and see how much the mean left out.

## History

The box plot and the habit of looking first both come from John Tukey, who set them out in *Exploratory Data Analysis* in 1977 [@tukey1977]. Tukey argued that before you fit a model or run a test, you should draw the data in simple ways and let the picture suggest what to ask, and he built a small kit of plots, the box plot among them, that a person could draw by hand at a desk. The box plot packed the five-number summary into a shape the eye could read in an instant, and it was built so that several groups could sit side by side on one scale.

The warning that a summary can agree while the data disagree was made in the same decade by Francis Anscombe, who in 1973 built four small data sets with the same mean, the same spread and the same fitted line, and showed that they look wholly different once drawn [@anscombe1973]. His four sets are still used to teach the point that numbers are not a substitute for a plot. Much later, Tracey Weissgerber and her colleagues went through the biology journals and showed that the bar chart of group data was still everywhere, still hiding small samples and odd shapes, and called for every point or a box plot in its place [@weissgerber2015].

## Where the idea is used

Looking first sits before every method that follows in this volume. Chapter 7 turns the spread you read off a plot into a number, the standard deviation, and Chapter 8 asks how far a result could sit from the truth. The permutation test of Chapter 9 and the p value of Chapter 10 both read a difference you should first have seen in a plot. When you reach the two-group comparison of Chapter 11, the first step is to draw the two groups side by side, as box plots or as every point, and only then to test them. The far value you learn to spot here returns whenever a single measurement threatens to steer a whole result.

## Other books

- *Exploratory Data Analysis* is the book that built the box plot and the habit of drawing data first; its plots are made to be drawn by hand [@tukey1977].
- *The Analysis of Biological Data* shows every kind of plot on real biological data and keeps the pictures ahead of the formulas [@whitlock2020].

## The main papers

- Tukey set out the box plot and the case for drawing data before testing it [@tukey1977].
- Anscombe built four data sets that share their summaries yet differ on sight, to show that a plot is not optional [@anscombe1973].
- Weissgerber and colleagues showed how common the group bar chart still is in biology, and what to draw instead [@weissgerber2015].

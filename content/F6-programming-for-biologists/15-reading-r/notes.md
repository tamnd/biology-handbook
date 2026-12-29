---
title: Notes
---

## Talk about it

1. R gives NA for a mean with a hole in it, and pandas skips the hole. Which of the two would you choose for a class of beginners, and which for a hospital?
2. A paper prints a formula and no script. Another prints a script of 900 lines and no formula. Which one do you understand first, and which one can you check?

One thing to show a friend: draw the cloud of @fig:f6-15-one-or-three on paper as three loose heaps. Ask for one line through all of it, and then for one line in each heap.

## History

The idea of a short sign language for models is older than R. In 1973 G. N. Wilkinson and C. E. Rogers published a way to write a model for an experiment with a few signs between the names of the variables [@wilkinsonrogers1973].

R itself began with Ross Ihaka and Robert Gentleman at the University of Auckland. They described it in 1996 as a language for data analysis and graphics [@ihaka1996]. It follows an older language with the name S, whose main author is John Chambers. The name R plays on this S and comes partly from the first names of its two authors. A group of people has looked after the language since 1997, and it is free for everyone to use, to read and to change [@rfaq2026].

The grammar of graphics is the work of Leland Wilkinson, who is not the author of 1973. Hadley Wickham put it into layers and wrote the package `ggplot2` [@wickham2010; @ggplot2book].

## Where the idea is used

Model formulas come back wherever this handbook meets the statistics of living things, above all in Volume F14, where a formula also says which rows belong to one tree or one nest. In this volume the last chapter, Leaving a trail, says how to keep a script so that it still runs in five years.

## Other books

- *R for Data Science*, by Hadley Wickham, Mine Çetinkaya-Rundel and Garrett Grolemund, teaches the pipe, the data frame and the plot from the first page on. It is free to read on the web [@wickham2023].
- The book of the package `ggplot2`, by Hadley Wickham, Danielle Navarro and Thomas Lin Pedersen, explains each part of a plot. It is free to read on the web too [@ggplot2book].
- *An Introduction to R*, by the people who make R, is short and exact. It comes with the language [@rintro2026].

## The main papers

- K. B. Gorman, T. D. Williams and W. R. Fraser (2014) is the study of the penguins. Read its part on statistics with this chapter in mind. To tell the sexes apart the authors compared 15 models, and each of them can be written as a formula [@gorman2014].
- H. Wickham, "A Layered Grammar of Graphics" (2010), explains why a plot is a sum of layers [@wickham2010].
- J. Lai and co-workers (2019) counted the tools of ecology in more than 60,000 papers [@lai2019].

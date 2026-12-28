---
title: The garden of forking paths
---

Picture the moment after the data are in and the plan was never written. You have a question, a table of numbers, and a wish to find an effect. At every turn there is a choice. Do you use the mean or the median? Do you keep the two odd readings or drop them? Do you test all the animals together or split them by sex? Do you compare the raw values or the change from the start? Each choice splits the path in two, and the paths branch again and again. The data sit at the mouth of a garden of forking paths, and you walk in looking for a way out marked significant [@gelman2014].

Here is why that garden is dangerous. The line for significance was built to let noise through only 1 in 20 times, for one test, chosen in advance. But the garden holds many paths, and if you walk them one after another until one comes out significant, you are no longer running one test. You are running many and keeping the first to pass. Chapter 13 showed this for groups: test enough pairs and a false alarm is near certain even when nothing differs. The forking paths are the same trap in another dress. Twenty dead tests give, on average, one that crosses the 1 in 20 line by chance, and that one is the one you would report. @fig:f4-16-forking-paths draws a small garden with four forks.

::: figure fig:f4-16-forking-paths {fig=f4-16-forking-paths width=0.9 alt="A tree branches from a single root on the left, headed your data, into many paths. At the first fork the branches are labelled mean or median. At the next, keep or drop the outlier. At the next, all animals or split by sex. At the next, raw value or change from start. The branches multiply to sixteen endpoints on the right, each a small circle. Fifteen of the circles are open and marked not significant, and one, reached by a particular set of choices drawn in the accent, is filled, ringed and marked significant. A label beside it reads the path you would report. A note reads walk enough paths and one crosses the line by chance."}
The garden of forking paths. Four harmless choices, each a fork, give sixteen ways to analyse one table of data. When the treatment does nothing, chance still lands about one of the sixteen below the line. A worker who walks the paths until one passes, then reports only that path, has run many tests and kept the one false alarm.
:::

This way of reaching a significant result has a name, whether it is done on purpose or by hopeful drift. **P-hacking** is trying many analyses of one data set and reporting the one that gives a p value below the line, while leaving the others unseen. The hacking can be the many measures, the many subgroups, the many ways to handle an odd value, or the peek-and-stop of collecting data until the p value dips. In every form the harm is the same: the reported p value counts one path and hides that many were walked, so it understates how easily chance on its own could have produced the result.

The worst part is how innocent each step feels. Few workers sit down to write out twenty tests and circle the lucky one. A worker tries the first analysis, sees nothing, thinks of a fair reason to try another, and stops the first time something appears, believing the appearance is the effect. The decisions were made one at a time, each for a reason that sounded right, each steered by a glimpse of the data. That steering is the whole of the damage, and it is invisible in the final paper, which shows one tidy test and no trace of the garden behind it.

::: example ex:f4-16-how-common (How common the garden is)
Head and colleagues used a program to collect p values from a large store of open papers and looked at how the values bunched [@head2015]. If every reported test were a single planned test, the p values right under the 1 in 20 line would be no more common than those in the band next to it. Instead they found more values right under the line, which is what you expect when analyses are pushed across the line and then reported. The study could not point to any one paper and call it p-hacked, because the garden leaves no trace in a single report. The mark shows only in the pile. The authors also judged that the harm is modest: the habit is common, but its effect looks weak next to the real effects the papers measure.
:::

The cure is not to stop exploring. Exploring data is how you find what to study next, and Chapter 6 told you to look at the data before any test. The cure is to keep exploring apart from testing, and to be honest about which you did. A result from a test named in the plan carries its false-alarm rate. A result found by walking the garden is a lead, not a finding, and the honest word for it is exploratory. Say how many paths you walked, or fix the one path in advance, and the garden loses its power to fool you.

::: check chk:f4-16-count-false-alarms
A laboratory runs forty tests on one data set where no treatment has any real effect, each at a line of 1 in 20. About how many significant results do you expect by chance, and why does reporting only those give a false picture?
:::

::: check chk:f4-16-name-the-fork
Name two forks in the analysis of a simple two-group experiment where a worker who wanted an effect could choose the branch that helps. For each, say what an honest report would do instead.
:::

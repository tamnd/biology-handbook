---
title: Many groups
---

::: figure fig:f4-13-opening-plate {fig=f4-13-opening-plate width=1 alt="Four columns of points up one scale of shoot height in centimetres, one column for each treatment: a control, fertiliser A, fertiliser B and fertiliser C. Within each column the five points sit close together, a narrow bunch. Across the columns the bunches sit at different heights: the control near thirteen, fertiliser B near fifteen, fertiliser A near seventeen, and fertiliser C near twenty-one. A short line marks the mean of each group. The gaps between the group means are wide next to the tight spread inside each group. A heading asks, do these groups differ at all?"}
Four groups of seedlings, one for each treatment, with the shoot height of every plant drawn up one scale. The heights are made up for this chapter. Inside each group the plants sit close together. The group means sit at different heights. This chapter asks one question of the whole picture: do the groups differ at all, or could gaps this wide come from the spread within the groups by chance? The answer compares the spread between the group means against the spread inside the groups.
:::

You have more than two groups to compare. Four trays of seedlings, each on a different feed. Three strains of a fly, each with its own lifespan. A control and three doses of a drug. The question is the plainest one in the subject: do the groups differ at all? You already have a test for two groups, the t test of Chapter 11, so the quick move is to reach for it again and run it on every pair. With four groups that is six t tests. The move feels safe, and it is the main trap of this chapter.

The trap is that each test carries its own chance of a false alarm, and the chances pile up. A single t test at the usual level has one chance in twenty of calling a difference when none is there. Run six such tests on groups that are in truth alike, and the chance that at least one of the six cries difference is no longer one in twenty. It is about one in four. Run enough tests and a false alarm is near certain. The more pairs you test, the more likely you are to find a difference that is not real.

So you need one test that answers the one question for all the groups at once: taken together, do these groups differ, or not? That test is analysis of variance. Its idea is to weigh two kinds of spread against each other. If the treatments do nothing, the group means still differ a little, because the plants within a group already differ, and a mean of a few plants wobbles. That wobble is the spread you expect from within-group variation on its own. If the treatments do something, the group means are pushed apart by more than that wobble. So you measure the spread between the group means, you measure the spread within the groups, and you take their ratio. A large ratio says the means are further apart than within-group variation can explain on its own.

That ratio is the F statistic, named for Ronald Fisher, who built the method in the 1920s for the farm trials at Rothamsted, where a field held many plots under many treatments at once [@fisher1925; @fisher1935]. This chapter builds the F statistic from the variance you already know of Chapter 7, reads what a large value means, counts the degrees of freedom that turn F into a p value, and ends with what you may and may not do after the test says yes.

## Goals

After this chapter you can:

- say why running a t test on every pair of groups raises the chance of a false alarm, and work out that chance for a given number of groups;
- split the total spread of the pooled data into a between-group part and a within-group part, and say what each part measures;
- build the F statistic as the ratio of the between-group spread to the within-group spread, and say what a value near one and a value well above one each mean;
- count the two degrees of freedom of an F statistic from the number of groups and the number of measurements, and use them to turn F into a p value;
- say what a significant result does and does not tell you, and name the planned comparison and the correction for many comparisons that come after it.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-13-ready
1. What does the variance of a group of measurements measure, and how do you work it out from the deviations? (Volume F4, Chapter 7.)
2. In Chapter 10 you met the p value. What does a small p value tell you about a result? (Volume F4, Chapter 10.)
3. The t test of Chapter 11 compares two groups. In one sentence, what does it weigh against what? (Volume F4, Chapter 11.)
4. A single test has a one in twenty chance of a false alarm. If you toss a fair coin that lands heads one time in twenty, what is the chance of no head in two tosses? (School mathematics.)
5. Work out $0.95 \times 0.95$. (School mathematics.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-13-chapter-map. The first stop sets the problem, the middle three build the test, and the last says what to do once it answers.

::: figure fig:f4-13-chapter-map {fig=f4-13-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, why not many t tests, two groups joined by a jagged line. Two, between and within, two columns of points with a wide gap between their means and a tight spread inside. Three, the F statistic, a tall fraction bar. Four, degrees of freedom and the p value, a right-skewed curve with a shaded tail. Five, after a significant result, a signpost with two arrows. The first stop sets the problem, the middle three build the test, and the last says what comes after."}
Five stops, in the order you meet them. You see why many t tests go wrong in @sec:why-not-many-t-tests, split the spread into between and within in @sec:between-and-within, build the ratio in @sec:the-f-statistic, count the degrees of freedom and read a p value in @sec:degrees-of-freedom, and learn what comes after a yes in @sec:after-a-significant-result.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. You grow seedlings under four feeds that are in truth all the same, and you run a t test on each of the six pairs. Guess the chance that at least one of the six tests calls a difference. Write a fraction or a percentage.
2. Four group means sit a little apart. What would you want to measure about the plants within each group before you decide the groups truly differ? Name it in a word or two.

@sec:why-not-many-t-tests answers the first question, and @sec:between-and-within answers the second.

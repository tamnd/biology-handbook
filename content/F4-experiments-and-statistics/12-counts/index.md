---
title: Counts
---

::: figure fig:f4-12-opening-plate {fig=f4-12-opening-plate width=0.96 alt="Two panels about a cross of pea plants. The left panel, headed what we counted, shows a tray of one hundred and sixty plants drawn as small dots, each dot a plant. The dots split into one hundred and thirty-two filled dots for purple flowers and twenty-eight open dots for white flowers. The right panel, headed what a three to one ratio predicts, shows the same one hundred and sixty plants split as the rule of inheritance would have it, one hundred and twenty purple and forty white. A bracket marks the gap between the twenty-eight white seen and the forty white predicted. A question across the top reads is the gap chance, or is the ratio wrong?"}
A cross of pea plants gives 132 purple flowers and 28 white, out of 160. The counts are made up for this chapter. A simple rule of inheritance predicts three purple for each white, so 120 purple and 40 white. The counts do not land on the prediction. The question of this chapter is how to tell a gap that chance by itself would make from a gap that says the rule is wrong. You cannot answer it by eye. You need a way to measure the gap and weigh it against chance.
:::

The data in this chapter are not measurements on a scale. They are counts of things that fall into groups. A plant has purple flowers or white. A seed sprouts or it does not. A treated animal lives or dies. You do not measure each one and take a mean. You count how many fall in each group, and the summary is a count or a share, not a mean with a spread. The earlier chapters built the mean, the standard deviation and the standard error for measurements on a scale. None of those fit a count, so counts need their own summaries and their own tests.

Counts are everywhere in biology, because so much of what you record is a yes or a no. Did the seed germinate? Did the fly carry the mutation? Did the patient recover? Each record drops one individual into one group, and the data are the tallies in the groups. Two questions come back again and again. Does one tally match a share you expected, such as the three to one of a genetic cross? And are two groupings linked, such as a treatment and whether an animal survived? This chapter answers both with one idea.

That idea is to compare the counts you saw against the counts you would expect if nothing of interest were going on, and to add up the gaps. Where the gaps are small, chance by itself can explain them, and the data fit the expectation. Where the gaps are large, chance by itself cannot, and the expectation is wrong. The measure that adds up the gaps is the chi-square statistic, and it feeds into the p value of Chapter 10 the same way the other statistics of this volume do. You saw a difference, you ask how often chance would make a gap that large, and the answer decides.

This chapter teaches the summary and the test for counts. You learn to give a share and its uncertainty, to test a tally against an expected ratio, to lay two groupings out in a table and test them for a link, to work out the counts that no link would give, to count the degrees of freedom of a table, and to know when the counts are too small for the test and what to do then.

## Goals

After this chapter you can:

- give a proportion from a count, and work out its standard error and a rough interval;
- test a set of counts against an expected ratio with the chi-square statistic, built as the sum of the squared gaps between observed and expected, each divided by the expected;
- lay two groupings out in a contingency table, and work out the counts expected if the two are not linked;
- count the degrees of freedom of a goodness-of-fit test and of a contingency table, and read the chi-square result as a p value;
- say when the counts are too small for the chi-square test, and name the exact test that replaces it.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-12-ready
1. A bag holds three red beads for every white bead. You draw one bead at random. What is the chance it is white? (School mathematics.)
2. A cross of pea plants is expected to give three purple flowers for each white one. Of 160 plants, how many of each colour does the ratio predict? (School mathematics.)
3. In Chapter 10 you met the p value. In one sentence, what does a p value tell you about a result? (Volume F4, Chapter 10.)
4. A square has its area worked out as its width times its height. A table has 4 rows and 3 columns. How many cells does it have? (School mathematics.)
5. Out of 50 seeds, 35 germinated. What share of the seeds germinated, as a fraction and as a decimal? (School mathematics.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-12-chapter-map. The first stop gives the summary of a count. The next two build the test, first against a fixed ratio and then across a table. The last stop is the warning for small counts.

::: figure fig:f4-12-chapter-map {fig=f4-12-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, a count is not a measurement, a stack of tally marks. Two, against an expected share, two bars of unequal height with a gap between them. Three, the contingency table, a two by two grid. Four, the chi-square test of a table, a grid with a summed gap symbol beside it. Five, when the counts are small, a grid with a tiny count flagged. The first stop gives the summary, the middle stops build the test, and the last warns against small counts."}
Five stops, in the order you meet them. You meet the proportion in @sec:a-count-is-not-a-measurement, test a tally against a ratio in @sec:against-an-expected-share, lay two groupings in a table in @sec:the-contingency-table, test the table in @sec:the-chi-square-test-of-a-table, and learn the limit for small counts in @sec:when-the-counts-are-small.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. A cross gives 132 purple flowers and 28 white, where a three to one ratio predicts 120 and 40. Does that gap look to you like something chance would make, or does it look too large for chance? Write your guess and one reason.
2. A drug is given to 50 animals and withheld from 50 more. In the treated group 45 live, in the untreated group 30 live. Does the treatment look linked to survival? Write yes or no, and say what you would compare to decide.

@sec:against-an-expected-share comes back to the first question, and @sec:the-chi-square-test-of-a-table comes back to the second.

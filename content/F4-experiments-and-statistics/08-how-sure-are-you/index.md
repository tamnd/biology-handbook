---
title: How sure are you
---

::: figure fig:f4-08-opening-plate {fig=f4-08-opening-plate width=1 alt="Two bell-shaped curves drawn over the same horizontal scale of leaf length in centimetres, both centred on the same mark. The wide, low curve is labelled the spread of single leaves, and a note says this is the standard deviation and a larger sample does not shrink it. The narrow, tall curve is labelled the spread of the sample mean, and a note says this is the standard error and it shrinks as the sample grows. A bracket under the wide curve spans many centimetres, and a much shorter bracket under the narrow curve spans a small part of a centimetre. A caption reads one measures the leaves, the other measures how well you know their mean."}
Two kinds of spread over the same scale. The numbers are made up for this chapter. The wide curve is the spread of single leaves, which a larger sample does not shrink. The narrow curve is the spread of the sample mean, which does shrink as the sample grows. This chapter is about telling the two apart and saying how sure you are of a mean.
:::

You have measured a sample and worked out its mean. The mean of your forty leaves is \qty{6.2}{cm}. Now comes the question that the whole study turns on: how sure are you? If you had picked forty other leaves from the same tree, you would have got a different mean, a little above or below \qty{6.2}{cm}. The true mean of all the leaves on the tree is a fixed number you cannot see, and your \qty{6.2}{cm} is a guess at it, made from a sample. This chapter measures how good the guess is.

The key is to keep two kinds of spread apart. One is the spread of the leaves themselves, which you met in the last chapter as the standard deviation. Leaves differ from each other, and a larger sample does not make them differ less. The other is the spread of the mean, the amount your sample mean would jump about if you drew the sample again and again. This second spread does shrink as the sample grows, and it is the one that answers how sure you are. The two look alike on a page, and biologists mix them up all the time, which is why this chapter ends with a firm rule about error bars.

By the end you can turn your mean and the spread of your data into a statement a reader can trust: the mean is \qty{6.2}{cm}, and the true mean lies, in all likelihood, within a stated interval of it. You can draw that interval, read one that someone else drew, and say what it does and does not promise.

## Goals

After this chapter you can:

- tell the spread of the data from the spread of the mean, and say which one a larger sample shrinks;
- work out the standard error of a mean from the standard deviation and the sample size, and say why it falls with the root of the sample size;
- build a confidence interval for a mean and read one that is drawn for you;
- say what a 95 percent confidence interval does and does not claim, and avoid the common wrong reading;
- state what each error bar in a figure means, and insist that every caption says so.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-08-ready
1. What is the standard deviation of a set of measurements, in words? (Chapter 7.)
2. A sample of leaves has a mean length of \qty{6.2}{cm}. What does the mean tell you, and what does it leave out? (Chapter 7.)
3. What is the square root of 100, and of 4? (School mathematics.)
4. Why does a larger sample give a better guess at the truth than a smaller one? (Chapter 5.)
5. A unit is the thing you assign a treatment to and that varies on its own. If you measure one leaf ten times, how many units is that? (Chapter 4.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-08-chapter-map. The first stop draws the line between the two spreads. The next two build the standard error and the confidence interval. The fourth says what the interval means, and the last lays down the rule for error bars.

::: figure fig:f4-08-chapter-map {fig=f4-08-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, two kinds of spread, a wide curve beside a narrow one. Two, the standard error, a narrow curve shrinking as a stack of samples grows. Three, the confidence interval, a mean with a bracket either side. Four, what the interval means, a row of brackets with one missing the true line. Five, every error bar says what it is, a bar with a tag that reads SE. The first stop separates the two spreads, the next two build the tools, and the last two guard against misreading them."}
Five stops, in the order you meet them. You separate the two spreads in @sec:two-kinds-of-spread, build the standard error in @sec:the-standard-error, build the confidence interval in @sec:the-confidence-interval, read its meaning in @sec:what-the-interval-means, and meet the rule for error bars in @sec:every-error-bar-says-what-it-is.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper.

1. You measure the length of 10 leaves and then of 1000 leaves from the same tree. In which sample is the spread of the single leaves larger, or are they about the same? In which sample is your guess at the true mean better?
2. Two teams measure the same quantity. Team A reports a mean with an error bar that reaches \qty{1}{cm} either side. Team B reports a mean with an error bar that reaches \qty{0.2}{cm} either side. Can you say which team is more sure of its mean? What would you need to know first?

@sec:two-kinds-of-spread answers the first question, and @sec:every-error-bar-says-what-it-is answers the second.

---
title: The unit
---

::: figure fig:f4-04-opening-plate {fig=f4-04-opening-plate width=1 alt="Two panels side by side under the question are these 300 or 3. The left panel shows three mice, drawn as three simple outlines, each with a hundred small dots inside it for the hundred cells measured from that mouse. The dots of the first mouse are one shade, the dots of the second mouse another shade, and the dots of the third mouse a third shade, so each mouse and its cells share a colour. A bracket under the three mice is labelled three mice, three units. The right panel shows the same three hundred dots tipped out into one cloud, all drawn in a single colour so the mouse each dot came from is lost. A bracket under the cloud is labelled three hundred cells, counted as if three hundred units. A line between the panels warns that the second count treats cells from the same mouse as if they stood on their own."}
Three hundred cells measured from three mice. On the left each mouse keeps its colour, so you can see that the hundred cells of one mouse are not three separate mice. On the right the colours are thrown away and the cells are poured into one heap, counted as three hundred on their own. This chapter is about which count is right, and what the wrong one does to your confidence.
:::

A laboratory gives a drug to three mice and a dummy to three more. From each mouse it measures a hundred cells, so the record holds six hundred numbers, three hundred from the treated side and three hundred from the dummy side. The report says the drug changed the cells, and it backs the claim with a difference so sharp that chance could not have made it, a p value near zero. The work looks strong. Six hundred measurements is a large study.

It is not. The drug was given to six mice, not to six hundred cells. A mouse got the drug or did not; a cell inside a mouse had no say. The hundred cells of one treated mouse share that mouse's blood, its genes, its age, its cage and the hand that dosed it. They are not a hundred separate tries of the drug. They are a hundred looks at one try. The study has six independent tries of the drug, three on each side, and the sharp p value came from counting a hundred looks at each mouse as if they were a hundred mice.

This is the question of the chapter: when you count your sample, what is the one thing you are counting? The thing you give a treatment to, and that can vary on its own, is the unit of the experiment. Here it is the mouse. Count the mice and you have an honest, small study. Count the cells and you have a large study that is a mirage, because most of its size is the same few animals seen again and again. The fault of counting the looks instead of the units is so common that one survey found it in nearly half of a sample of published studies [@lazic2018]. This chapter shows you how to see the unit, how to tell a true repeat from a repeat look, and how to count and analyse so your confidence is real.

## Goals

After this chapter you can:

- name the experimental unit of a study, the thing a treatment is given to that can vary on its own, and tell it apart from the thing you measure;
- tell a biological replicate, an independent unit, from a technical replicate, a repeat look at one unit;
- say what pseudoreplication is, and spot it in a design that counts repeat looks as independent units;
- explain why counting the wrong unit shrinks the error bars and the p value without making the result any surer, using the idea that looks at one unit are alike;
- analyse a nested study the right way, by making one number for each unit first and then comparing the units.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f4-04-ready
1. What makes a test fair, in one sentence? (Chapter 1.)
2. What is a control group, and why does an experiment need one? (Chapter 2.)
3. You flip a fair coin and it lands heads. Does the next flip know what the last one did? What does it mean to call two measurements independent? (School mathematics.)
4. The mean of five numbers is their sum divided by five. If you measure one plant five times, what does the mean of those five readings tell you about, the one plant or plants in general? (School mathematics.)
5. A farmer gives a new feed to the cows in one field and the old feed to the cows in another, then weighs every cow. What did the farmer give the feed to, a field or a cow? (Chapter 1.)
:::

## The map of the chapter

The way through the chapter is in @fig:f4-04-chapter-map. The first two stops build the idea of the unit and the two kinds of repeat. The third names the common fault, the fourth shows why it fools you, and the last shows the plain cure.

::: figure fig:f4-04-chapter-map {fig=f4-04-chapter-map width=0.9 alt="A path with five stops, left to right, each with a number and a small icon. One, what gets the treatment, a syringe pointing at a single mouse. Two, two kinds of repeat, one mouse beside a stack of cells. Three, the common fault, a crossed-out cloud of dots. Four, why it fools you, a wide error bar shrinking to a narrow one. Five, doing it right, three dots each becoming one dot. The first two stops build the unit and the kinds of repeat, the third names the fault, the fourth shows why it fools you, and the last shows the cure."}
Five stops, in the order you meet them. You find the unit in @sec:what-gets-the-treatment, tell the two kinds of repeat apart in @sec:biological-and-technical, meet the common fault in @sec:the-common-fault, see why it fools you in @sec:why-it-fools-you, and learn the cure in @sec:doing-it-right.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. A team tests a drug on three mice and measures a hundred cells from each. A second team tests the same drug on three hundred mice and measures one cell from each. Both report three hundred cell measurements per side. Which study gives you more confidence that the drug works, and why?
2. You water one tomato plant with a new feed and measure the height of its six fruits. A friend says you have six measurements of the feed. Do you agree? Write yes or no, and say what the six fruits are six of.

@sec:why-it-fools-you answers the first question, and @sec:what-gets-the-treatment answers the second.

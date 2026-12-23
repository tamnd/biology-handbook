---
title: Honest digits
---

::: figure fig:f1-02-opening-plate {fig=f1-02-opening-plate width=1 alt="A number line of the count of cells in one human body, running from 20 trillion to 40 trillion. Two readings sit on it. The first, from 2013, is a single sharp point at 37.2 trillion, with no bar around it. The second, from 2016, is a shorter point at 30 trillion with a wide bracket across it, from about 25 to about 35 trillion, marked give or take. A note asks which reading is the more honest."}
Two counts of the cells in one human body. The reading of 2013 gives a sharp 37.2 trillion and no bar [@bianconi2013]. The reading of 2016 gives about 30 trillion and a bracket for how far the true number may lie either way [@sender2016]. This chapter is about which of the two is the more honest, and why the plainer number wins.
:::

How many cells are in your body? For a long time the books said about one hundred trillion, $10^{14}$, and added that the bacteria on you outnumbered them ten to one. Both figures were guesses passed from book to book, and both were wrong. In 2013 a group in Italy added up the cells of each kind of tissue, one by one, and reached a sharp-looking answer: 37.2 trillion, $3.72 \times 10^{13}$ [@bianconi2013]. Three years later a group in Israel did the sum again, more carefully, and reached about 30 trillion, $3 \times 10^{13}$, with roughly the same count of bacteria, not ten times more [@sender2016].

So one book says 37.2 trillion and another says 30 trillion. A reader wants to know which is right. But that is the wrong question, and learning why is the whole point of this chapter. The number 37.2 trillion looks more exact, with its three digits, and for that reason it is the worse answer. Nobody knows the count of cells in a body to three digits. Bodies differ; the biggest group, the red blood cells, is counted from a small sample of blood and a guess at your total blood; every step carries a slop of ten or twenty per cent. A count good to ten per cent cannot have a true digit in the "point two" of 37.2. That last digit is noise dressed as knowledge. The honest answer says only what it knows: about 30 trillion, give or take a few trillion. One true digit, and a range for the rest.

This is a habit of mind, not a rule about cells. Every number in biology comes from a measurement or an estimate, and every measurement and estimate has a width. A number written without regard for that width lies about how much it knows. In this chapter you learn to write a number so that it tells the truth about itself: with the right unit, in the powers of ten that make its size plain, with only the digits that are real, and with a range in place of a false point. You already met the idea of an [[order-of-magnitude]] in Chapter 1, the step from one power of ten to the next; here you learn how many digits to trust within a step, and how to say honestly where a number stops being sure.

## Goals

After this chapter you can:

- say why a measured number must carry a unit, and read a measurement as a value times a unit;
- write a number in scientific notation, $a \times 10^{n}$, and name the prefixes from nano to tera;
- say how many **significant figures** a number has, and why 300 and $\qty{3.00e2}{}$ do not claim the same thing;
- explain why 37.2 trillion is a false precision for the cells in a body, and 30 trillion is not;
- give a measured or estimated count as an **honest range**, a low and a high, rather than a single over-exact point;
- measure the thickness of one sheet of paper by measuring many sheets, and report it with its range;
- say, for a number taken from a paper or a database, how precise its source lets it be.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f1-02-ready
1. How many metres are there in one kilometre, and how many millimetres in one metre? (School mathematics.)
2. Write $10^{3}$, $10^{6}$ and $10^{-3}$ as ordinary numbers. (School mathematics.)
3. What is an order of magnitude, and how many orders of magnitude separate a millimetre from a kilometre? (Volume F1, Chapter 1.)
4. A shop sells apples at a price for each kilogram. Why is "3" not an answer to "how much does this bag weigh", while "\qty{3}{kg}" is? (General knowledge.)
5. You measure a desk with a ruler marked in millimetres and get \qty{742}{mm}. Which digit of that reading is the least sure? (School mathematics.)
:::

## The map of the chapter

The way through the chapter is in @fig:f1-02-chapter-map. It follows one number, the count of cells in a body, from the news headline to an honest statement of it, and picks up the tools of honest counting on the way: the unit, the powers of ten, the count of true digits, and the range. The lab of @sec:measure-and-report needs only a thick book and a ruler, so you can do it on the first day.

::: figure fig:f1-02-chapter-map {fig=f1-02-chapter-map width=0.9 alt="A path with six stops, left to right, each with a small icon. The number in the news: a newspaper with a big figure. A number needs a unit: a ruler with a tag. The powers of ten: a ladder of tens. How many digits are real: a number with its last digit faded. A range, not a point: a bracket on a line. Measure and report: a stack of paper under a ruler. The last stop is set a little below the line."}
Six stops. The first sets the puzzle of the two counts. The middle four build the tools of an honest number: the unit, the powers of ten, the count of real digits, and the range. The last is a measurement you make yourself and report honestly.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. Two books give the number of cells in a human body: one says 37.2 trillion, the other says 30 trillion. Which number do you trust more, and why? Write down your reason before you read the chapter.
2. You want to know the thickness of one sheet of paper from this book, but your ruler cannot measure anything thinner than a millimetre, and one sheet is far thinner than that. Can you still find the thickness of one sheet with that ruler? Say how, or say why not.

@sec:a-range-not-a-point answers the first question, and @sec:measure-and-report answers the second.

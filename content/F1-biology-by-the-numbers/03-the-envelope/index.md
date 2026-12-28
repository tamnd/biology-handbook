---
title: The envelope
---

::: figure fig:f1-03-opening-plate {fig=f1-03-opening-plate width=1 alt="The back of an envelope with a worked guess on it, written as a chain of factors. It reads: three million people in the city, divided by three people to a home, gives a million homes; one home in thirty has a piano, giving thirty thousand pianos; one tuner keeps a thousand pianos in a year, giving about thirty tuners. The last line is ringed: about thirty piano tuners. No measurement was taken; only guesses were multiplied."}
Enrico Fermi's question on the back of an envelope. How many piano tuners work in Chicago? Nobody looked it up. Split the question into factors you can each guess, multiply them, and a firm order of magnitude comes out: a few tens of tuners, not hundreds and not three. This chapter teaches the method and how to carry its honesty through to the end.
:::

How many piano tuners work in the city of Chicago? Enrico Fermi, a physicist who taught there, liked to set his students questions like this one, with no data to look up and no obvious way in [@weinstein2008]. The point was not the pianos. It was to show that a person who refuses to be frightened by a hard number can still reach a useful answer, by breaking the question into smaller questions that each have a sensible guess. Chicago holds about three million people. Count about three to a household, so about a million households. Perhaps one household in thirty owns a piano, so about thirty thousand pianos. A piano is tuned about once a year, and one tuner, doing a few a day, keeps up with about a thousand pianos. Thirty thousand pianos over a thousand each is about thirty tuners. The telephone book of the day listed a number near this, and no step of the guess was more than a rough stab.

That is the move this chapter is built on. You already know from Chapter 1 how to place a number on the ladder of sizes, and from Chapter 2 how to say honestly how many of its digits you trust. Here you learn to produce a number in the first place, for a quantity nobody has handed you: the leaves on a tree, the red cells in a drop of blood, the ants in a field. The tool is the estimate on the back of an envelope, and it has three parts, each a section of this chapter. Split the quantity into factors you can guess. Give each factor an honest low and high, as you learned to do for a measurement. Combine a low and a high into one middle number the right way, by their [[order-of-magnitude]], and carry the width through to the end.

The last part is where the craft lies, and it is why this chapter sits next to Chapter 2. A guess of "between 10 and 1000" is an [[honest-range]] like any other, and the honest single number to stand for it is not the ordinary average. You will see why, and meet the geometric mean, the right middle for numbers that span powers of ten. By the end you can make an estimate, state it with a range, and check it from a second direction, which is the surest sign that a guess is sound.

## Goals

After this chapter you can:

- make an estimate for a quantity nobody has measured, by splitting it into factors you can each guess and multiplying them;
- give each factor an honest low and high, as you learned to do for a measurement in Chapter 2;
- take the geometric mean of a low and a high, and say why it is the right middle for guesses that span powers of ten;
- carry the low and the high through the multiplication, so the answer comes out as a range and not a bare point;
- check an estimate from a second, independent direction, and read agreement to within a factor as support;
- score your own estimate against a real count as a ratio, and say what the ratio tells you.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f1-03-ready
1. What is an order of magnitude, and how many orders of magnitude separate 100 from 100000? (Volume F1, Chapter 1.)
2. Give a measured count as an honest range, a low and a high, in place of one point. Why is the range the honest report? (Volume F1, Chapter 2.)
3. Multiply $2 \times 10^{2}$ by $3 \times 10^{3}$ and write the answer in scientific notation. (School mathematics.)
4. Work out $\sqrt{4 \times 9}$, and the ordinary average $(4 + 9)/2$. Which of the two is larger? (School mathematics.)
5. Write "about one hundred thousand" in scientific notation, and say how many significant figures it claims. (Volume F1, Chapter 2.)
:::

## The map of the chapter

The way through the chapter is in @fig:f1-03-chapter-map. It follows one method through one running example, the leaves on a tree, and builds the method one step at a time. First the whole idea, with the piano tuners. Then the three moves: split into factors, set a low and a high for each, and combine them with the geometric mean. Then the full run on the tree, a check from a second direction, and the same method stretched across the scales of life. The lab of @sec:the-leaves-on-a-tree needs only a jar and some rice, so you can do it on the first day.

::: figure fig:f1-03-chapter-map {fig=f1-03-chapter-map width=0.9 alt="A path with seven stops, in two rows, each read from left to right, each with a small icon. The piano tuners: an envelope with a ringed answer. Split into factors: a number branching into a product of smaller numbers. A low and a high: a bracket on a line. The geometric mean: a point halfway between a low and a high on a scale of tens. The leaves on a tree: a tree with a twig picked out. Check from a second direction: two arrows meeting. Estimates across scales: a row of things of growing size."}
Seven stops. The first shows the whole method on Fermi's pianos. The middle three build it: split into factors, give each a low and a high, and take the geometric mean. The last three run it in full on the leaves of a tree, check the answer a second way, and carry the method from a jar of rice to the life of a planet.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. Think of a large tree in a park in summer. How many leaves does it carry, to the nearest power of ten? Write your single best guess, and the lowest and highest you would not be shocked by.
2. Your low guess for some factor is 10 and your high guess is 1000. You must pick one number to stand for the pair. Is their ordinary average, 505, the best choice, or should the single number be smaller? Say why.

@sec:the-leaves-on-a-tree answers the first question, and @sec:the-geometric-mean answers the second.

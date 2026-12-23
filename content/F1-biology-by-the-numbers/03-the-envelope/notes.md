---
title: Notes
---

## Talk about it

1. A Fermi estimate reaches a number with no measurement at all, only guesses multiplied together. Does that feel like cheating? What makes the answer trustworthy to a factor of a few, and where would you refuse to trust it?
2. The method rests on errors cancelling: some factors are guessed too high, some too low, and the product lands near the truth. When does that cancelling fail, so that the errors pile up the same way instead of cancelling?
3. A doctor reads a clinical figure of "200 cells in a sample" and a sloppy figure of "about 200". One came from a careful count, the other from a glance. The Fermi method is the glance done honestly. Where in medicine or biology is a good order-of-magnitude guess worth more than a slow exact count?

One thing to try with a friend: pick a Fermi question, such as the number of blades of grass on a football pitch, and each of you estimate it separately, writing down your factors. Then compare, not the answers, but the factors. You will usually agree on the power of ten and part company on one guess, and that one guess is where the real uncertainty lives.

## History

The method carries the name of Enrico Fermi, a physicist who was known for reaching good numbers from almost nothing. His standing question, how many piano tuners work in Chicago, became the teaching example for a whole way of thinking, and he is said to have estimated the yield of the first atomic test by dropping scraps of paper and watching how far the blast pushed them. The habit is older than the name: careful scientists have always checked a measurement against a rough guess, because a result that is off by a factor of a thousand is usually wrong in a way the guess can catch.

The geometric mean is far older still. It was one of the three means the ancient Greek mathematicians studied, beside the arithmetic mean and the harmonic mean, and it is the natural middle whenever quantities are compared by ratio rather than by difference. That it is the midpoint on a logarithmic scale is the fact Volume Z proves in Lean, so the handbook's claim that the geometric mean sits halfway between the low and the high on the ladder of sizes rests on a checked theorem, not on a picture by itself.

## Where the idea is used

The envelope is the working method of the rest of the handbook. Chapter 1 gave the ladder of sizes, Chapter 2 taught honest digits and the range, and this chapter turns a range into a tool: split a quantity you cannot measure into factors you can guess, bracket each factor low and high, take the geometric mean, and multiply. Every later chapter that asks "roughly how many", "roughly how fast", or "roughly how big" uses it. Before you trust a figure from a paper or a database, estimate it yourself first; if the two agree to a factor of a few, both are probably sound, and if they do not, one of them hides an error worth finding. That second-direction check is the single most useful habit this volume teaches.

## Other books

- *Guesstimation*, by Lawrence Weinstein and John Adam, is the book of the method: the Fermi question of the piano tuners, the trick of the geometric mean of a low and a high guess, and dozens of worked cases from everyday life [@weinstein2008].
- *Cell Biology by the Numbers* applies the same habit to the cell, giving sizes, rates and counts as rough numbers and teaching the reader to reason in orders of magnitude [@milo2015].
- *Physical Biology of the Cell* carries estimates and simple models through the whole of cell biology and is a good next step [@phillips2012].
- *Scaling: Why is Animal Size So Important?*, by Knut Schmidt-Nielsen, is the classic on how quantities change with the size of an animal, the idea behind the across-scales section [@schmidtnielsen1984].

## The main papers

- Weinstein and Adam set out the Fermi method, the piano-tuner question and the geometric mean of a low and a high guess [@weinstein2008].
- Schmidt-Nielsen's book on scaling shows how a rate or a count changes with the size of an organism, letting one estimate carry across scales [@schmidtnielsen1984].
- Bar-On, Phillips and Milo weighed the living matter of the whole Earth, the top rung of the across-scales figure [@baron2018].
- *Cell Biology by the Numbers* collects the rough numbers of the cell with their sources [@milo2015].

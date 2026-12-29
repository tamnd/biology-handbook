---
title: Notes
---

## Talk about it

1. Is a row of numbers that comes from a rule "by chance", if nobody can tell it from thrown dice? What would you need to see before you change your mind?
2. A journal could ask for the seed of each analysis with chance. What would that prevent, and what would it not prevent?

Try this with a friend: each of you writes down a row of 100 coin tosses, H and T, invented in the head. Then toss a real coin 100 times. Look for the longest run of equal letters in each row. Whose is the shortest?

## History

Before there were machines for it, chance came out of books. In 1927 Leonard Tippett published a table with 41,600 digits, taken from a census report [@lecuyer2017random].

In the 1940s John von Neumann proposed to let the computer make its own digits by a rule: square a number and take the digits in the middle. His rule often ends in a short ring [@lecuyer2017random], as you can see in @exr:f6-11-middle-square. He had no illusions about it. Whoever makes random digits by arithmetic, he wrote, lives "in a state of sin" [@vonneumann1951random].

In 1979 Bradley Efron turned the computer into a tool for asking how sure a result is [@efron1979bootstrap].

## Where the idea is used

- An evolutionary tree is drawn from a table of DNA letters. In 1985 Joseph Felsenstein proposed to draw the columns of this table again with putting back, build a tree each time, and count how often a branch comes back [@felsenstein1985bootstrap]. The number at the branches of many published trees is this count.

- A simulation of a population throws dice for each birth and each death. Chapter 12, A small world, does it.

## Other books

- *An Introduction to the Bootstrap* by Bradley Efron and Robert Tibshirani [@efron1994book].
- *The Go Programming Language* is a book on the whole language [@donovan2015]. It is older than the package `math/rand/v2`.

## The main papers

- The paper that gave the bootstrap its name [@efron1979bootstrap].
- Where it works and where it fails [@bickel1981bootstrap], and a method with smaller resamples that helps in some of these cases [@bickel2008extrema].
- Weldon's dice, thrown again by a machine [@labby2009dice], and a look at both series [@dimitriadis2016dice].
- The penguins of Palmer Station [@gorman2014] and their open table [@horst2020].

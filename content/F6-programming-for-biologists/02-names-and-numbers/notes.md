---
title: Notes
---

## Talk about it

1. Go refuses to add a whole number to a floating-point number, and it refuses a variable that nobody uses. Other languages let both pass. When is a strict helper better in a laboratory, and when does it only cost time?
2. Your group has 40 tables from the last ten years. In half of them the masses are in g, in the others in kg, and the headings say "mass". How would you find out which is which? What would you never dare to assume?

## History

The idea of a number whose point can move is older than most computers. Konrad Zuse finished his machine Z3 in Berlin in 1941. It already calculated with binary floating-point numbers of 22 on-off digits [@wikiz3]. For a long time each maker of machines had his own form, and the same program could give different results on two of them. The common form that Go uses for `float64` is the standard IEEE 754 [@gospec2026]. David Goldberg wrote the guide that many programmers still read when a sum looks odd [@goldberg1991].

Exact constants, which made the first line of our program say `0.3`, are a choice of the people who made Go. One of them, Rob Pike, explained it with a wish: numbers in the text of a program should be numbers, as on paper, until a box takes them [@pikeconstants2014].

## Where the idea is used

Chapter 7, Files and tables, gives a name and a type to each column of a table with 344 penguins. Each test of a calculation, from Chapter 6 on, uses a tolerance.

## Other books

- *The Go Programming Language* has a chapter on the basic types of Go, for readers who want all of them [@donovan2015].
- *Introduction to Bioimage Analysis* shows with many pictures what the types of a picture do to it, and it is free to read [@bankheadpoint2022].

## The main papers

- The penguins of Palmer Station, and how they were weighed [@gorman2014].
- The genomes of the lungfishes [@schartl2024].

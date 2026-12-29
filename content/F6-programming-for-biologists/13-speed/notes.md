---
title: Notes
---

## Talk about it

1. Think of a task in your day that grows with the square of the number of people, such as finding a date that suits everybody. How does your group avoid the many pairs?
2. A program saves you an hour each week, and you do not understand how it works. What do you need to see before you put its result in a report?

## History

Binary search looks so plain that nobody expects a fault in it. Joshua Bloch, who worked on the library of the language Java, told another story in 2006. The sum of `low` and `high` can grow too large for its box, as in Chapter 2, Names and numbers, when a list has about a billion values. This fault had been waiting in the library for about nine years. The same page quotes the book of Jon Bentley: the first binary search was published in 1946, and the first one that was right for all lengths only in 1962 [@bloch2006]. In our program the boxes have 64 bits, and no list of today comes near the limit.

In 1990 Stephen Altschul and co-workers published BLAST, a fast way to compare a sequence with many others. The method gives up a little certainty for much speed: it approximates the best match and may miss a weak one [@altschul1990]. The version of 1997 was about three times faster than the first [@altschul1997].

Of Gene Amdahl's paper of 1967 we have seen only the record, not the text [@amdahl1967].

## Where the idea is used

Chapter 14, Reading Python, shows operations on a whole array, which are fast because a loop runs inside a finished library. The worlds of Chapter 12, A small world, get slow when each animal looks at each other animal. Now you know the shape of that growth, and a grid of drawers is the cure.

## Other books

- *The Go Programming Language*, by Alan Donovan and Brian Kernighan, has two chapters on goroutines and shared boxes, and a part on benchmarks [@donovan2015].
- "Data Race Detector" is the page of the tool `-race`, with examples of common races [@gorace2026].

## The main papers

- S. F. Altschul and co-workers, "Basic local alignment search tool" (1990) [@altschul1990].
- H. Li and R. Durbin, "Fast and accurate short read alignment with Burrows-Wheeler transform" (2009), is free to read. Its introduction compares the ways to find a place for a read, and you now know two of them [@li2009].

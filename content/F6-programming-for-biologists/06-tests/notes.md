---
title: Notes
---

## Talk about it

1. The laboratory of the opening found its fault, wrote to the journal, and withdrew five articles. What does it cost a person to do this? What could a laboratory do so that such a letter becomes easier to write?
2. Should a journal ask for the tests of each program that made a figure? Who would read them?

One thing to try: take a pocket calculator, an app that counts steps, or a kitchen scale. Find an input whose answer you know, and test it. Then find an input where it fails.

## History

In 1950 Richard Hamming described how to add signs to a message so that a machine can find a wrong one and set it right [@hamming1950]. The number of differing places is the ruler in that work. In 2008 Micah Hamady and co-workers used the same idea for DNA. They made tags of eight letters at distance 3 or more, and with them they read 286 samples in one run, among them river water, hot springs and air [@hamady2008].

The moth of 1947 did not invent the word bug. The entry in the logbook says "First actual case", and that is a joke only for people who used the word already. Grace Hopper, whom you met in Chapter 1, told the story in many lectures, and so it became known [@chmmoth].

## Where the idea is used

Chapter 7, Files and tables, tests a function that reads a table with gaps. Chapter 8, Sequences, uses rules like those of @sec:a-rule-for-every-input: a strand of DNA that is turned round twice is the same strand again. Chapter 11, Dice, asks how to test a program whose output is made by chance. Chapter 16, Leaving a trail, lets a machine run all tests each time you save a version.

## Other books

- *The Go Programming Language*, by Alan Donovan and Brian Kernighan, has a chapter on tests that goes on where this one stops [@donovan2015].
- The page of the package `testing` of the makers of Go lists all that `t` can do. Among other things it describes *fuzzing*, in which the machine changes inputs by chance and looks for one that breaks the program [@gotesting2026].

## The main papers

- G. A. Petsko, "And the second shall be first" (2007): the mirror image, told in two pages that are free to read [@petsko2007].
- G. S. McMaster and W. W. Wilhelm, "Growing degree-days: one equation, two interpretations" (1997): what happens when a method has one name and two meanings [@mcmaster1997].
- G. Wilson and co-workers, "Good enough practices in scientific computing" (2017): small habits, among them a small test data set. The authors left unit tests off their list on purpose, because they saw few people who work by themselves take them up. Read their reason, and decide whether this chapter has convinced you [@wilson2017].

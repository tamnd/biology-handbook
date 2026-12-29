---
title: Notes
---

## Talk about it

1. A map makes you choose what counts as the same. Are the flowers of one bush one plant or ten? Who should decide this in a group of ten people who count together, and when?
2. Gleason had numbers for 240 squares and showed that a formula fails for a whole tract of land. Do you know a forecast from the news that reads a line far outside its data?

One thing to try: take a shopping receipt. What is one row, and what are its fields?

## History

The question of species and area is older than any computer that could fit a line. In 1921 Olof Arrhenius published a formula in *The Journal of Ecology* from counts in 13 kinds of vegetation near Stockholm [@arrhenius1921]. The squares had an area of \qty{1}{dm^2} each. (We have seen only the record of this paper.) A few months later Gleason answered from the New York Botanical Garden in five pages. They called the formula "wholly erroneous", worked out what it says for large areas, and offered a line of another form [@gleason1922].

The curve of Arrhenius, a line when both axes are logarithms, became a common one. The 794 curves of the survey of 2006 show how much its slope varies [@drakare2006]. Volume L8 tells this story with islands.

There is a sad sentence near the end of Gleason's paper: a large part of the data, collected for this purpose, was lost. The paper gives no reason. Chapter 16, Leaving a trail, is about how to make such a loss less likely.

## Where the idea is used

A slice of structs is the form in which most data of this volume will pass through your programs. In Chapter 7, Files and tables, the rows come from a file with 344 penguins. In Chapter 8, Sequences, a map holds the genetic code, with three letters on the left of the card and an amino acid on the right. In Chapter 12, A small world, each animal of a made-up population is a struct, and the population is a slice. `fitLine` comes back in Chapter 10, Pictures of data, and in Chapter 15, Reading R.

## Other books

- *The Go Programming Language*, by Alan Donovan and Brian Kernighan, has a long chapter on these types, with exact drawings of the memory and many exercises [@donovan2015].
- "Go slices: usage and internals", by Andrew Gerrand, is a short page of the makers of the language. It shows what the small box holds: a place, a length, and how far the row could grow [@gerrandslices2011].

## The main papers

- H. A. Gleason, "On the relation between species and area" (1922), is five pages long, sharp and easy to read, and the scan is free. Read it with the program beside you [@gleason1922].
- S. Drakare and co-workers, "The imprint of the geographical, evolutionary and ecological context on species-area relationships" (2006), puts 794 curves together [@drakare2006].

# Predation test of the peppered moth

**The data are not here yet.** This folder has no `SHA256SUMS` and no `extract/`, and it gives no result. On 2026-12-28 Dryad gave the files only to a person who is logged in. A chapter must not print a number from this data set before the extract is here.

## What is known without the files

- The data set has no table file, such as a CSV file. It holds the slides (PDF, 6.1 MB) and the text (PDF and plain text) of a talk by Michael Majerus in Uppsala on 22 August 2007, with a readme file for each. The numbers of moths by form and by year must be typed from the slides or the text, if they are there.
- The page of the data set describes a predation test of six years with 4,864 released moths, and a daily selection against the dark form of about 0.1. These two numbers are from the abstract on the page. They were not computed here.

## How to complete this folder

1. A person logs in to Dryad, opens the page of the data set, and downloads the files into a new empty folder outside this repository.
2. Run `python3 -I fetch.py FOLDER`. It checks each file against the size and the MD5 sum of Dryad and writes `SHA256SUMS`.
3. Find the slide or the paragraph with the moths released and eaten, for each form and each year. Type the counts into `extract/`, with the page of each count in `CITATION.md`.
4. Check that the released moths add to 4,864. Put here the counts eaten and not eaten of each form by year, and the difference in survival.

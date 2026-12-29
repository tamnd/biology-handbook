---
title: Papers that keep the error
---

In 2010 an advertisement offers cells of the prostate, line JCA-1, for research. For nine years it has been in print that this line is the bladder line T24. The paper is in every library. Who will tell the person who reads the advertisement?

## Counting papers on the wrong cells

In 2017 Serge Horbach and Willem Halffman, who study how science works, asked a plain question [@horbach2017]. How many papers have been written on cells with a wrong name?

They took 451 lines with no known true stock from the register of that time. For each they searched a large database: the name of the line in the title, the summary or the list of topics, or a link to the first paper on the line. They counted 32,755 papers. More than half of these, 57 percent, came out in 2000 or later. Together they had been cited by about half a million other papers.

For two lines they read the papers one after the other. ALVA-31 and JCA-1 were sold as cells of the prostate, and in 2001 both were shown to be older lines. @fig:f7-03-papers shows what came after. For JCA-1, 14 of the 18 later papers used the old name as before.

::: figure fig:f7-03-papers {fig=f7-03-papers width=1 alt="Two rows of small sheets, papers that came out after 2001. ALVA-31: 22 sheets, two of them dark with a tick. JCA-1: 18 sheets, three of them dark with a tick. A key says: dark, the paper names the mistake."}
Papers on two lines that came out after the line was shown to be false. Dark: the paper says that the name is wrong. Counts of Horbach and Halffman.
:::

## What "a conservative estimate" means

The authors call 32,755 a conservative estimate. The word is about the direction of the error. When you have to make a choice that you cannot check, you choose so that the true number is *at least* as large as yours.

They searched only for lines that are known to be false. They left out lines whose name is a common word or number, and lines of which somewhere a true stock exists. They searched one way of writing the name, although T-24, T24 and T 24 are all in use. They looked at titles, summaries and topics, and not at the whole text. Each of these choices makes the count smaller. There is one error in the other direction: some papers in the count use the line under its right name, or only write about it.

::: example ex:f7-03-how-many-are-wrong-hits (Take away the wrong hits)
The authors read samples of the papers they had found, and 6.5 percent did not belong there. They say that it is at most 10 percent. Take the worst case. Then $32755 \times 0.90 = 29480$ papers remain.

Now the size of the whole. The authors estimate that there are 4.5 to 5 million papers on cells. The share is $32755/4500000 = 0.0073$, less than one in a hundred.
:::

Less than one paper in a hundred is not "all of biology is wrong". But 30,000 papers are more than a person can read in a life. In a small field that lives on two or three lines, one false line can be half of the evidence.

## Why the error stays

Nobody in this story needs to have done anything dishonest. The authors of the count say themselves that almost all of it is honest error, and that their list accuses nobody. Then why does it go on?

Start with the paper itself. It is printed, and it does not change. When a line falls, the news stands in *another* paper, and nothing on the first page of the old one points to it.

Then the cost of asking. To test the bottle costs little beside a year of salary. To learn that it is false may cost the year.

And last, a bottle goes on by post. A collection can take a false line out of its list. The tubes that were sent out before are still in the freezers of the world.

What would help? Horbach and Halffman propose one sentence beside each old paper: line X in this study is known to be false, and is line Y. It accuses nobody, and it leaves the measurements standing, for they may be right for Y. Lorsch, Collins and Lippincott-Schwartz wrote in 2014 about what those who pay for research, those who print it and each laboratory can do [@lorsch2014].

## A methods section, read with a pencil

Here is a paragraph as it might stand in a paper. (It is invented.)

"MCF-7 cells were a gift of Dr K. They were grown in standard medium with antibiotics. Mice were C57BL/6. All experiments were repeated three times."

::: example ex:f7-03-read-a-paragraph (Four questions to four sentences)
*Who are they?* MCF-7 is not in the register of false lines, and that is a good sign. But there is no profile and no date. Missing: the test of identity.

*Are they without guests?* "With antibiotics" says nothing about guests with no wall. Missing: the test for mycoplasma.

*Are they still what they were?* No passage number, no letter after C57BL/6, no source of the mice. Missing: the history.

*What does "repeated three times" repeat?* Three dishes from one bottle share all these faults. [[pseudoreplication|Pseudoreplication]] is the name for counting them as three.

Rewritten, it takes three lines more. "MCF-7 cells came from a cell bank in 2025. Their STR profile matched the reference at 13 places (97 percent) in March 2026. They were used within ten passages, and tested for mycoplasma each month by a DNA stain and a copy test, with negative results. Mice were C57BL/6J, and controls were littermates."
:::

::: compare cmp:f7-03-four-doubts (Four doubts about the material)
| | Wrong line | Mixture | Mycoplasma | Drift |
| --- | --- | --- | --- | --- |
| What is in the bottle | cells of another person | cells of two persons | the right cells and bacteria | descendants that have changed |
| Which test shows it | STR profile against a reference | STR profile with 3 or 4 numbers at many places | DNA stain and a copy test | reading the genome, and a comparison with an early stock |
| What this test misses | the tissue, and changes since | a guest below a few cells in a hundred | a trace, for the stain; dead guests, for the copy test | changes in places that nobody reads |
| Which control catches it | a second line that must differ | a pure sample of each | one dish known clean, one known to have guests | littermates, or the gene put back |
:::

@cmp:f7-03-four-doubts puts the whole chapter in one table. It is the control for the material, and it stands beside the controls of Chapter 2, which ask whether the method worked.

::: check chk:f7-03-after-the-news
Of 18 papers on JCA-1 that came out after 2001, three name the mistake. Your friend says: "So 15 teams were careless or dishonest." What do you answer?
:::

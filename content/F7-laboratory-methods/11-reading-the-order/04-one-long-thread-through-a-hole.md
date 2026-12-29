---
title: One long thread through a hole
---

A page of a notebook, dated 25 June 1989, shows a hole in a membrane and three letters of a DNA chain that are drawn through it by a voltage. The notebook belongs to David Deamer. DNA carries charge, so an electric field could pull it through a narrow hole. On its way it blocks the stream of small ions, and each letter might block it by its own amount [@deamer2016].

The methods so far need many copies, since one molecule gives too little light. This idea needs one molecule only.

## The first proof

::: evidence ev:f7-11-through-the-hole (Does the thread pass through the hole?)
*Question.* Can an electric field pull a single chain of DNA or RNA through a hole in a membrane, and can it be seen in the current?

*Method.* John Kasianowicz, Eric Brandin, Daniel Branton and David Deamer put one protein pore into a thin membrane between two salt solutions [@kasianowicz1996]. Its narrowest place is about as wide as a single chain. They applied a voltage, measured the current, and added chains on one side.

*Control.* The open pore with no chains gave a steady current. Double strands, which are too wide, were tested as well. In another test an enzyme that cuts one kind of RNA chain was added.

*Result.* With chains, the current broke off for short moments and lost 85 to 100 percent of its size. The shortest breaks came with chains of any length. Longer breaks lasted longer when the chains were longer. Double strands gave the shortest kind only. The enzyme changed the breaks of the chain that it cuts: more of them, then too short to be seen. It did nothing with a chain that it does not cut.

*Rules out.* That the long breaks came from the salt, from chains that only knock at the hole, or from an effect of the enzyme on the membrane.

*Open.* The order of the letters. The chains ran through far too fast.
:::

So 1996 is the year of the first proof that a thread goes through, and not of the first read. Between the two lay a problem of speed. In a free run a letter stays in the narrow place for a few millionths of a second, too short to tell it from the next.

The answer was a brake. In 2012 two groups put a copying enzyme on the thread, too big to go through. It lets the DNA pass only as fast as it works, some 2.5 to 40 letters each second in one study [@cherf2012]. Now the current had *steps*, and for a known DNA the steps came as expected [@manrao2012].

## Steps of current

Look at @fig:f7-11-one-molecule (a). The current stays at one level and jumps to another. Each jump means that the thread moved on by one letter.

::: figure fig:f7-11-one-molecule {fig=f7-11-one-molecule width=1 alt="(a) A blue thread runs down through a hole in a membrane. Beside it the current against time goes up and down in steps. In the middle, while eight T pass, it stays flat for a long time. (b) A circle of two strands with a loop at each end. Beside it five passes of ten letters lie under each other, with a wrong or missing letter here and there in a frame. The vote below them gives G A T T C A G A C T, with no fault."}
One molecule at a time, not to scale. (a) A thread in a pore, and the current drawn by a program that gives each group of five letters its own level and adds noise. (b) A circle that is read many times, with made-up faults. The vote is taken in each column.
:::

You might expect four levels, one for each letter. There are more, for the narrow place is longer than one letter, and about five letters sit in it at once. All five shape the current.

::: example ex:f7-11-levels (How many levels?)
With four kinds of letter and five places there are
$$ 4^5 = 1024 $$
different groups of five. Each has its own level, and many levels lie close together. When the thread moves on, one letter leaves the group and a new one comes in. So each letter takes part in five levels in a row, and the computer looks for the order of letters that fits them all best.
:::

Now think of a row of eight T. Five T sit in the narrow place. The thread moves on, one T leaves, and one T comes in. The current does not change, and only the *time* is left to count by.

::: example ex:f7-11-flat-run (Eleven or twelve?)
A pore of recent years lets about 450 letters pass in one second [@delahaye2021]. So twelve letters T take
$$ 12/450 = 0.0267 $$
seconds, and eleven take $11/450 = 0.0244$ seconds. The difference is about 2 thousandths of a second.

The enzyme does not tick like a clock. Suppose that the time of twelve letters varies by 10 percent from thread to thread (a made-up number). That is $0.1 \times 12 = 1.2$ letters. Then nobody can tell eleven from twelve in one read.
:::

So a run of the same letter that is longer than the narrow place is a blind spot. The late trace of @sec:four-colours-in-a-row had trouble at the same place, for another reason.

## Watch one enzyme copy

A second way reads one molecule with light. A single copying enzyme sits at the bottom of a well that is much narrower than the wavelength of light. The light reaches only a thin layer at the bottom of such a well [@levene2003]. A dyed letter that the enzyme holds while it builds it in stays longer than those that swim past, and it gives a flash [@eid2009]. The order of the flashes is the order of the letters.

One pass makes many faults. A flash is too short and is missed, or a letter stays for a moment and leaves again. But there is a cure. Close a double strand at both ends with a loop, and you get a circle [@travers2010]. The enzyme runs round and round, and reads the same piece again and again, as in @fig:f7-11-one-molecule (b). A fault that comes by chance falls on a new place each time, and the vote removes it. In 2019 Aaron Wenger and co-workers needed about ten passes to get down to one error in 1,000. Their circle reads were 13,500 letters long on average and 99.8 percent right [@wenger2019].

::: definition def:f7-11-long-read (Long-read sequencing) {lean="none: a term of laboratory practice"}
**Long-read sequencing** reads one molecule of DNA at a time, over thousands of letters, with no cluster of copies. A pore measures a current while the thread passes, or a camera follows one copying enzyme.
:::

How long is long? In the first 353 reads of a pore run with the same yeast [@enaf7ch11], the middle one has 9,294 letters and the longest 29,219. There is no crowd that gets out of step. A read is as long as the piece of DNA that came in whole.

*What is measured?* A current, or flashes, against time. *What is assumed?* That each step is one letter, and that the levels learned from known DNA hold for this DNA. *How does it fail?* A step is missed, or a run gives no steps. *What does a reader ask to see?* The error counted on a known DNA from the same machine and the same program.

::: check chk:f7-11-current-stays
In a pore five letters sit in the narrow place. For how many levels in a row does the current stay the same in a run of 5, of 8 and of 12 equal letters?
:::

::: check chk:f7-11-same-miss
In a circle read, nine passes of ten say that a run has eleven letters A. In truth it has twelve. Could that be chance, if a single pass is wrong at this place one time in five? What else could be behind it?
:::

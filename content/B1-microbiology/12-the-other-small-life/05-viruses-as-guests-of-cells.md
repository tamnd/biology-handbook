---
title: Viruses as guests of cells
---

A glass of broth stands in the warmth and is cloudy with *Escherichia coli*. Somebody adds one drop of clear liquid that has passed through a filter with holes too fine for any bacterium. For a while nothing happens. Then, within some minutes, the glass gets clear. The bacteria are gone. Now one drop from this glass clears the next glass, and one drop from that the one after.

A poison would get weaker from glass to glass. This drop does not. Whatever is in it makes more of itself, and only where there are bacteria. It is a *bacteriophage*, a virus of bacteria, or *phage* for short. The word comes from the Greek for eating, but you will see that it eats nothing.

A [[virus>]] is a particle with genes of DNA or RNA in a coat of protein. It has no ribosomes and makes no ATP. Outside a cell it does nothing at all: it does not grow, feed or move by its own force. This book uses phages as its example, for they infect no person, animal or plant.

## A particle with a tail

@fig:b1-12-t4-and-curve (a) shows phage T4, one of the largest and best known. Its head is a box of protein, \qty{119.5}{nm} long and \qty{86}{nm} wide [@fokine2004]. In it lies one thread of DNA. Below the head is a tube in a sheath of about \qty{92.5}{nm}, then a plate, and six long thin tail fibres, which people call its legs [@leiman2010]. No other thing in biology looks so much like a machine for landing on the Moon. But it has no motor and no fuel. It drifts until it hits something.

::: example ex:b1-12-thread-in-a-box (A thread in a box)
The DNA of T4 has 168,903 base pairs [@miller2003]. Each base pair adds \qty{0.34}{nm} to the length of the helix.

*Length.* $168903 \times 0.34 = 57427$ nanometres, or about 57 micrometres.

*Compare with the head.* $57427/119.5 = 481$. The thread is about 480 times as long as its box.

To pack it, a motor of the phage pushes the DNA into the head while the host pays with its ATP. So the DNA in a full head is under pressure.
:::

## How a phage uses a cell

@fig:b1-12-phage-strip goes with the four steps.

::: mechanism mech:b1-12-phage-cycle (From one phage to hundreds)
1. *Bind.* The tips of the legs meet a molecule on the skin of the cell and stick. If they do not fit, the phage drifts on.
2. *Enter.* The plate opens and the sheath gets short. The tube goes through the outer skin, and the DNA slides into the cell. The coat stays outside.
3. *Build.* The cell reads the genes of the phage as if they were its own. Its ribosomes make the proteins of the phage, and its ATP pays. The cell's own DNA is cut up. Heads, tails and legs are built apart and then join by themselves.
4. *Burst.* A protein of the phage opens the inner membrane, and an enzyme cuts the wall. The cell bursts, and the new phages drift away.

::: figure fig:b1-12-phage-strip {fig=b1-12-phage-strip width=1 alt="Four panels with the same rod-shaped cell. Panel a: a phage stands with its legs on the skin of the cell, and the ring of cell DNA lies inside. Panel b: the tail is short, and a thread of phage DNA enters the cell while the empty-going head stays outside. Panel c: inside the cell lie empty heads, tails and full phages, and the ring of cell DNA is in pieces. Panel d: the wall is open at one side and many phages leave."}
From one phage to many. This is a drawing. A phage T4 is about a tenth as long as its host, and here it is drawn at about twice its true size.
:::
:::

Step 2 has a famous proof. In 1952 Alfred Hershey and Martha Chase marked the protein of phages in one batch and the DNA in another. After the start of an infection they shook the coats off the cells in a kitchen mixer. Most of the protein mark came off with the coats, and most of the DNA mark was in the cells [@hershey1952]. So the genes go in and the coat stays out. Volume B2 tells it in full.

## A curve with one step

How many new phages come from one cell? A light microscope does not show them, but they can be counted. Mixed with many bacteria on a plate, each phage makes a round hole in the lawn of bacteria. One hole stands for one phage, or for one infected cell.

::: definition def:b1-12-burst-size (Burst size) {lean="none: a term of virology"}
The **burst size** is the mean number of new virus particles that one infected cell sets free.
:::

::: evidence ev:b1-12-one-step (Do phages leave the cell one by one or all at once?)
*Question.* Do new phages leak out of a cell bit by bit, or do they come all at once?

*Method.* Emory Ellis and Max Delbrück let phages bind to *E. coli* for a short time. Then they thinned the mixture strongly, so that new phages would not find another cell. At fixed times they put samples on plates and counted the holes [@ellis1939].

*Control.* In a later study of T4 each sample was split in two. One half was treated so that all cells opened. It showed the phages that were already complete inside [@rabinovitch1999].

*Result.* For a time the number of holes stayed the same. Then it rose steeply within some minutes, and stayed at the new height. The step was about 60-fold on average. In single cells the numbers went from a few to about 200.

*Rules out.* A slow leak, for it would give a slope from the start. Growth of the phage by halving itself, for then there would be 2, 4 or 8 and no long wait with nothing.

*Open.* The curve counts phages that make a hole. In their tests only about four in ten of the particles did.
:::

::: figure fig:b1-12-t4-and-curve {fig=b1-12-t4-and-curve width=1 alt="Panel a: phage T4 with a long six-sided head, a striped tail, a plate and six bent legs, beside a bar of 50 nanometres. Panel b: a graph of phages for each infected cell against minutes after infection, from 0 to 60. In rich food a dashed line for phages inside and outside leaves the ground after about 12 minutes and levels at 247 after about 32. A solid line for phages outside follows about two minutes later to the same height. In poor food both lines rise later and reach only about 58."}
(a) Phage T4, to scale, with a bar of 50 nanometres. (b) Curves for T4 at 37 degrees in fast cells (rich food) and slow cells (poor food). Dashed lines count all complete phages, solid lines only those outside. The curves are calculated from the values that Avinoam Rabinovitch and co-workers fitted to their counts [@rabinovitch1999].
:::

Read panel (b) from the left. For a dozen minutes there is no complete phage anywhere, not even inside. Parts are being made. Then complete phages pile up in the cells. The cells do not keep step, so the lines are bent and not broken. On average a rich cell has its first phage after about 18 minutes, and bursts after 24.

::: example ex:b1-12-burst (Read a burst size)
In rich food the first phages are complete after 18.3 minutes on average. The cells burst after 23.6 minutes. In between a cell completes 46.6 phages in each minute.

*Burst size.* $(23.6 - 18.3) \times 46.6 = 247$ phages for each cell.

In poor food the first are complete after 27.5 minutes, the burst comes after 40.9, and the rate is 4.3 in a minute.

*Burst size.* $(40.9 - 27.5) \times 4.3 = 58$.

So a well-fed cell gives four times as many phages in little more than half the time. The phage brings the plan, and the cell brings the workshop.
:::

## The phage that waits

T4 always bursts its cell. Phage lambda has a second way. Often its DNA joins the DNA of the cell and is copied with it, for hundreds of generations, and the cell lives well. Damage to the DNA of the cell can end the peace, and then the phage builds and bursts. Chapter 9 told you how such guests carry genes from cell to cell. Volume G2 opens its switch of genes.

## Alive or not?

A phage has genes, varies and is shaped by [[natural-selection>|selection]]. It has no ribosome, no food and no membrane of its own. Whether you call it alive depends on which of the signs you ask for. That is a question about a word. The useful sentence is this: a virus *has* a life, and it has it inside a cell.

::: check chk:b1-12-weaker-or-not
In the first test the drop kept its strength from glass to glass. Suppose each time you add one drop to a thousand drops of fresh broth. How many times weaker would a poison be after three glasses?
:::

::: check chk:b1-12-read-the-gap
In @fig:b1-12-t4-and-curve (b), what does the space between the dashed and the solid line mean?
:::

::: check chk:b1-12-thin-the-mixture
Why did Ellis and Delbrück thin the mixture after the phages had bound? What would the curve look like if they had not?
:::

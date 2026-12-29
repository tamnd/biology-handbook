---
title: A gate is a decision
---

On the screen are thousands of dots. Somebody moves a finger across the glass and closes a line round a cloud. The machine writes a number beside it: 40 percent. The finger took two seconds, and the number goes into the paper.

Why draw a line at all? Not every event is a cell that you asked about. Some are dust. Some are pairs. Some are dead cells, which often glow with a dull light of their own. Before you can say "40 percent of the cells are green" you must say 40 percent of what.

::: definition def:f7-15-gate (Gate) {lean="none: the name of a rule for choosing data"}
A **gate in flow cytometry** is a rule, drawn as a line or a closed shape in a plot, that says which events are counted in the next step. The events outside stay in the file, and the count goes on without them.
:::

## Three plots, one after another

Follow 10,000 events through @fig:f7-15-three-gates. They are made-up numbers from a small program, so we know the truth: 40 percent of the living single cells are green.

*Whole cells.* The first plot has forward light and side light. The small, weak events in the corner are dust and broken bits. The line A leaves them out and keeps the whole cloud: 8,501 events.

*Single cells.* The second plot has the area and the height of the pulse. A single cell lies on a steep band. A pair has twice the area at the same height, so it lies below the band. It is left out, and 7,503 events stay.

*Living cells.* A red dye was added that cannot pass the skin of a healthy cell. A cell that has lost the use of its skin takes it up and turns red. The cells below the line are not red: 6,805 events.

*Green cells.* The last line cuts these in two. To its right are 2,701 events.

::: figure fig:f7-15-three-gates {fig=f7-15-three-gates width=1 alt="Three plots of dots in a row. 1: side light against forward light, dust in the lower left corner. A solid line A encloses the whole cloud of cells, a dashed line B only its lower half. 2: height against area, the single cells on a steep band and the stuck pairs below it. 3: red against green, dead cells on top, below them a dark and a green cloud. Below: A keeps 8,501, 7,503, 6,805 and 2,701 events, 40 percent; B keeps 4,026, 4,026, 3,466 and 720, 21 percent."}
The same 10,000 events with two choices for the first gate. Below the plots stand the events that are left after each gate. Gate A takes the whole cloud of cells, gate B only the smaller half. Made-up numbers; the plots show one event in about fourteen.
:::

::: example ex:f7-15-two-answers (One file, two answers)
With gate A the share of green cells is
$$ \frac{2701}{6805} = 0.40. $$
Now somebody draws the first gate more tightly. They draw line B, and the same steps now keep 4,026, 4,026 and 3,466 events. (Pairs are large, so line B has left them out at once.) Of the last, 720 are green:
$$ \frac{720}{3466} = 0.21. $$
It is the same tube, the same machine and the same file. Forty percent has become 21.
:::

What happened? In this culture the green cells are a little larger, as cells often are after a change of food. Gate B took the small ones. So it chose by the thing that was to be measured, without a word about green light. Volume H4 has a name for a hidden third thing that ties two others together, [[confounding>]].

Is the second answer wrong? It is the right answer to another question: how many of the small cells are green? The fault begins when the text says "of the cells".

By counting, the uncertainty is small: with 6,805 cells the [[standard-error|standard error]] is 0.6 percentage points. The step from one gate to another is 19 points. This is [[systematic-error|a steady lean]], and no number of cells cures it.

What does each gate do for the answer? Leave one out and count again. Without the gate for single cells the share is 43 percent, because a dark cell beside a green one counts as green. Without the gate for living cells it is 43 percent too, because of the dull glow of the dead. In a sample with many dead cells the shift would be large.

::: pitfall pit:f7-15-red-not-dead (Red is not the same as dead)
The red dye says that the skin of the cell let it through. After heat or another strong stress the skin of a yeast cell can leak for some time and close again. Hazel Davey and P. Hexley stained yeast cells right after such stress and again a short time later. About 7 percent of the cells had closed their skin in between [@davey2011]. So "red" is what was measured. "Dead" is a claim, and it needs a second test, such as whether the cell can still divide.
:::

## A line drawn before you look

Where does green begin? In the third plot there is a gap, and the line goes through it. Ophelia Venturelli and co-workers did so with yeast on two sugars: their line lies near the lowest point between the two peaks [@venturelli2015]. Often there is no gap. The dark cells have some light of their own, their *own light*, and weak green cells begin where it ends. Now it matters who draws the line, and when.

Take the line from cells that cannot be green. Write it down, and then open the file of the sample. In @fig:f7-15-line-from-control the cells without the gene of the glowing protein are such a [[control-group|control]]. They must be the same strain, grown in the same way, and measured on the same day with the same settings of the detectors.

::: figure fig:f7-15-line-from-control {fig=f7-15-line-from-control width=1 alt="Two histograms of green light, one above the other. Above the control without a gene for GFP, one peak at 10. Below the sample, a high peak at 10 with a broad shoulder to the right. A solid line at 32 leaves 1 percent of the control and 30 percent of the sample on its right. A dashed line at 22 leaves 5 percent and 39 percent."}
The line comes from the control. The solid line leaves 1 percent of the control on its right side. The dashed line is a guess by eye on the sample. Made-up numbers, 2,000 cells in each chart.
:::

::: example ex:f7-15-line-from-control (What the line costs)
Control and sample have 2,000 cells each. We put the line where 20 cells of the control are left on its right, one percent. In the sample 591 cells lie to the right of it:
$$ \frac{591}{2000} = 0.30. $$
A line by eye, at the foot of the peak, gives 787 cells, 39 percent. In the program that made the numbers 40 percent of the cells have the gene turned on, though many of them weakly.

So the eye came nearer? Here it did, by luck. The control says that 5 percent of the dark cells lie beyond that line too, and without the control nobody would know. The strict line misses weak green cells, and it tells you how many dark ones it lets in. "30 percent of the sample and 1 percent of the control lie beyond the line" is a statement that you can use.
:::

A line at one percent is a habit and no law. If the green cells are one in a thousand, one percent of false ones would bury them.

When there is more than one dye, one more control is needed: for each colour, cells that have this colour and no other. @sec:colours-that-spill-over shows what they are for. A guide by Holden Maecker and Joseph Trotter sorts the controls by what each can do [@maecker2006].

## Try it with five readers

You need no laser to see how much a line by eye depends on the eye. Five persons and @fig:f7-15-lab-dots will do.

::: figure fig:f7-15-lab-dots {fig=f7-15-lab-dots width=1 alt="Two plots of dots, green light against forward light, without any line. On the left the control with 45 dots, a few in the lower left corner and one cloud in the lower half. On the right the sample with 90 dots, a few in the corner, a cloud in the lower half and a loose cloud above it that runs into the first."}
Two plots for the lab, without a line. The control has cells without the gene of the glowing protein. Dots in the corner are dust. Made-up numbers.
:::

::: lab lab:f7-15-five-readers (Five readers, one plot) {kind=home kit=kitchen adult=false hazard=0 minutes=40 days=1 replicates=5 people=others control="the plot of cells without the gene, read with the same line"}
*Question.* Do five persons agree better on a share when a control tells them where to put the line?

*Your prediction.* Write down the smallest and the largest share that you expect from the five, first by eye and then with the control.

::: safety
Each reader has to agree that you use the answer. Write a letter for each person and no name. Nobody is tested: a line by eye has no right place.
:::

*You need.* Five readers, two copies of @fig:f7-15-lab-dots for each, or sheets of thin paper to lay over the page, a ruler and a pencil.

*Steps.*

1. Cover the control. Each reader works without seeing the others.
2. Ask the reader to leave out the dust in the corner and to draw one level line where green begins. Count the dots above it and all dots outside the corner. Their quotient is the first share.
3. Take a new copy and uncover the control. Now give a rule: the line goes where two dots of the control stay above it.
4. Carry the line over to the sample at the same height, and count again. This is the second share.

*From ten counts to an answer.* For each way write the five shares in a row and take the largest minus the smallest. Compare the two spans.

*What could be wrong.* All readers see the plot by eye first, so practice may help the second way. Let some start with the control. A dot on the line can be counted in two ways, so agree on a rule before you begin.
:::

Nobody has done this lab yet with our figure, so the answers in the exercises are made up and say so.

## What to ask of a figure with gates

Look for four things. Is there a picture of the gates, in their order, with the count or the share beside each? Is the control shown with the same line? How many events are left at the end? And was the line fixed before the sample was seen, as in a [[preregistration|plan written in advance]]? A paper of 2008 lists what authors have to tell about samples, instrument and gates [@lee2008]. Programs can find the clouds without a finger. They remove the hand and not the choice, for a program has settings [@oneill2013].

::: check chk:f7-15-which-gate
In @fig:f7-15-three-gates, what would the share of green cells be with no gate at all? 3,850 of all 10,000 events lie to the right of the green line. Why is this close to 40 percent and still not a good answer?
:::

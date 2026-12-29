---
title: The channels came later
---

You have a curve that fits, and a story about four bolts. How much of the story do you now believe? At the end of their paper Hodgkin and Huxley wrote that the agreement "must not be taken as evidence that our equations are anything more than an empirical description" of how the membrane changes. Other equations of another form could have fitted the clamp records as well. The success, they said, was no evidence for the moving gates that they "tentatively had in mind" [@hodgkin1952].

Is this only modesty? No. A flat start and a prompt fall can come from four independent gates, from five, or from two gates with two steps each. All of them pass the test of the curve. To choose between them you need *another kind of measurement*.

## First hint: a poison that takes only one part

The equations have a separate term for each ion. This was tested in 1964. Tetrodotoxin, the poison of the puffer fish, was given to the giant axon of a lobster under the clamp. The early sodium current was gone. The late potassium current stayed [@narahashi1964]. So the two terms stand for two different things in the membrane.

## Second hint: the gates carry charge

If a gate answers to voltage, it must itself be charged, and its movement must be a tiny current. In 1973 Clay Armstrong and Francisco Bezanilla blocked the ions and found it: a brief outward current, before the sodium way opens [@armstrong1973].

## Seeing one channel

The strongest evidence needed a finer tool. Erwin Neher and Bert Sakmann pressed a glass pipette with a fine tip onto a muscle fibre of a frog, so that only a tiny patch of membrane lay under it. If that patch held one channel, its current could be seen by itself [@neher1976].

::: evidence ev:f5-11-single-channel (Does the smooth curve come from single steps?)
*Question.* The clamp shows a conductance that glides. Does each channel glide, or does each one jump between shut and open?

*Method.* A pipette isolates a small patch of a muscle cell of a rat, grown in a dish. The voltage is stepped up by 40 mV, 300 times, and the current of the patch is recorded each time [@sigworth1980].

*Control.* The mean of all the records is compared with the smooth sodium current that is known from whole cells.

*Result.* Each record shows square pulses: the current jumps to one size, stays for about a millisecond, and jumps back. The pulses come at different moments in each record. The conductance of one open channel is about 18 picosiemens. The *mean* of the 300 records rises and falls smoothly, like the current of a whole membrane [@neher1992].

*Rules out.* This rules out one channel that opens a little, and it also rules out a slow swelling of the membrane as a whole.

*Open.* It does not yet show how the protein moves when it opens.
:::

@fig:f5-11-channels shows how a smooth curve grows from jumps. So $m^3h$ is not a degree of openness, but a *chance*: with 0.17, about 170 of a thousand doors are open.

::: figure fig:f5-11-channels {fig=f5-11-channels width=1 alt="Panel a: eight traces over 6 milliseconds, each for one simulated sodium channel, three of them with one square pulse and five flat. Panel b: the share of open channels in 10, 300 and 3,000 runs. The first is a jagged staircase, the last lies almost on the smooth line m cubed h, which peaks at 0.17."}
From jumps to a curve. (a) Eight runs of one channel with three $m$ gates and one $h$ gate, for a step to 50 mV at time zero. High means open, and five of the eight never open. (b) The share of open channels among 10, 300 and 3,000 runs, and the line $m^3h$. This is a simulation with the rates of the chapter, and not a recording.
:::

## The gates get a body

The potassium channel turned out to have four equal subunits around one pore [@mackinnon1991], and later X-rays showed them [@doyle1998]. In a channel that answers to voltage, each of the four has a charged part that moves [@long2005]. In a sodium channel four such parts surround the pore as well [@payandeh2011]. Is that not a triumph for the number four? Careful. It was chosen because it was good enough, and in some places the picture turned out wrong.

| Part of the equations | What was found later | Verdict |
|---|---|---|
| Separate ways for sodium and potassium | One can be blocked, and the other stays | Right |
| A gate has two states | A channel jumps between shut and open | Right for the door |
| Gates carry charge | A gating current was recorded | Right |
| Four equal gates for potassium | Four subunits; each makes at least two moves | Half right |
| Gate $h$ is independent of $m$ | Channels must mostly open first, and then the block comes | Wrong |

In a potassium channel of the fruit fly, four independent gates with one step each do not fit the measured currents. Two moves in each of four subunits fit them [@zagotta1994]. And the block of the sodium channel comes with a delay after the step, which an independent $h$ cannot give [@bezanilla1977]. In spite of this, the curves for a normal spike come out well.

So a model can be right about *what* and wrong about *how*. The equations told how open the ways are, and that was enough to predict the spike. They could not tell which machine opens them. @sec:the-gates-of-the-spike gave you a fit, and only this section gave you a mechanism.

::: check chk:f5-11-two-models
Two students fit the same clamp records. One uses four gates and the other two gates with two steps each. Both fit well. Name one measurement that could decide between them.
:::

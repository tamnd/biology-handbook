---
title: How fast is a touch?
---

Knock your elbow on the edge of a table at the wrong place, and your little finger tingles. Nothing touched the finger. A nerve runs over the inner side of the elbow, close under the skin, and on to the little finger [@orthoinfoulnar]. You hit the wire in the middle, and the feeling is that of its end.

Something runs in this wire. Volume S21 calls it the [[nerve-impulse>]]: a short change of the voltage across the membrane of a nerve cell, which runs along the cell from one end to the other. Volume N1 explains how it is made. Here you need only this: it reaches the next place later. How much later?

## One trial is not enough

Suppose that a shock at the toe is answered by the hand after 0.2 seconds. Can you divide the length of the way by this time and get the speed of the nerve? No. The 0.2 seconds hold more than the trip. The skin needs a moment to take up the shock. The brain needs time. The muscles of the hand need time to pull. You do not know how long each of these takes.

Helmholtz had a way round this. Do the same trial at two places. The skin, the brain and the hand are the same in both, so their times are the same too, whatever they are. Take the difference, and all of them drop out. What is left is the time for the extra piece of nerve.

$$ \text{speed} = \frac{\text{extra length of nerve}}{\text{extra time}} $$

@fig:a2-06-two-places shows the two trials. You used the same trick for the runner in the opening of the chapter.

::: figure fig:a2-06-two-places {fig=a2-06-two-places width=1 alt="Panel a: a frog's calf muscle hangs from a clamp, and its nerve lies stretched to the right, 60 millimetres long. A pair of wires touches the nerve near the muscle at place 1, another pair touches the far end at place 2. The muscle pulls a small lever below it. Panel b: two bars of time, one below the other. Each bar begins with a shock and ends with the pull. The bar for place 2 has the same grey part as the bar for place 1 and in addition an accent coloured part, marked extra time."}
(a) The nerve of a frog with its muscle, and two places for the shock. (b) The two times. The hatched part is the same in both, although nobody knows what it is made of. The plain part is the trip from place 2 to place 1. The bars are a drawing and not to scale.
:::

## The needle and the frog

No clock of 1850 with hands could show times so short. Helmholtz used a method that others had tried for the speed of bullets. An electric current through a coil pushes a magnet with a needle. If the current flows only for a moment, the needle gets a short push, and it swings further the longer the current flowed. So the swing measures the time [@schmidgen2002].

::: evidence ev:a2-06-frog-nerve (Does the message in a nerve need time?)
*Question.* Does the impulse need a time that can be measured, and what speed does it have?

*Method.* A calf muscle of a large frog with its nerve was kept at a temperature between 2 and 6 degrees Celsius. The shock to the nerve closed the current of the instrument, and the pull of the muscle broke it. The swing of the needle gave the time between the two. The shock went first to one place of the nerve and then to another, 50 to 60 millimetres away.

*Control.* The near place is the control for the far place. Only the place of the wires on the nerve changed.

*Result.* The far place needed 0.0014 to 0.0020 seconds more. That gives 25 to 43 metres in a second [@schmidgen2002].

*Rules out.* A message without delay, and a message as fast as light or as a current in copper.

*Open.* The nerve was cold and came from a frog. The trial says nothing yet about a warm person.
:::

Forty metres in a second is 144 kilometres in an hour: a fast car, and not a flash of light. Hodgkin and Huxley later predicted such a speed for the thick nerve fibre of a squid from its electric properties [@hodgkin1952]. Volume F5 follows their calculation.

::: example ex:a2-06-frog-speed (The numbers of the frog)
The longest nerve and the shortest delay give the highest speed. With $d = \qty{0.060}{m}$ and $t = \qty{0.0014}{s}$,
$$ v = \frac{d}{t} = \qty{43}{m/s}. $$
The shortest nerve and the longest delay give the lowest. With $h = \qty{0.050}{m}$ and $T = \qty{0.0020}{s}$,
$$ u = \frac{h}{T} = \qty{25}{m/s}. $$
:::

## The same trick with people

A person gets a weak shock at one place of the skin and, as soon as it is felt, moves a hand or the teeth. All the answers took between 0.12 and 0.20 seconds. The toe took longer than the lower back, and the finger longer than the neck. The first pair gave 62.1 metres in a second, the second pair 61.0 [@schmidgen2002].

Two nerves and nearly one result: it was too good. When others repeated the trials, they found about 34 and about 26 metres in a second. In a letter of 1864 the physiologist Emil du Bois-Reymond passed on what Helmholtz now thought: he had perhaps "dropped the divisor 2 at some point". A later round in his own laboratory gave 33.9 metres in a second. And then, in the summer of 1869, another one gave 64.6 [@schmidgen2002]. @fig:a2-06-speeds shows them all.

::: figure fig:a2-06-speeds {fig=a2-06-speeds width=1 alt="Panel a: speeds of human nerves as measured between 1850 and 1869. Dots at 62.1 and 61.0 for 1850, 34 for 1861, 26 for 1865, 33.9 for 1867 and 64.6 for 1869, on a scale from 0 to 80 metres per second. Panel b: bars for speeds measured in single fibres of people today. Touch fibres from 34 to 40 metres per second, fast pain fibres about 33.5, slow pain fibres about 1. Above them a bar for the largest motor fibres from 80 to 120, on a scale from 0 to 120."}
(a) Six results for one question in twenty years. The point for 1867 stands for the late 1860s. (b) Four classes of fibres as we know them today, with the range or the mean of each. Both scales are in metres per second.
:::

A slip in the sums does not explain why the results went on jumping. Look at what the method asks for.

::: example ex:a2-06-small-difference (Why the factor two was so hard to see)
Let the toe be $d = \qty{0.90}{m}$ further along the nerve than the lower back. With $v = \qty{62.1}{m/s}$ the extra time is
$$ t = \frac{d}{v} = \qty{0.0145}{s}. $$
With $u = \qty{34}{m/s}$ it is
$$ T = \frac{d}{u} = \qty{0.0265}{s}. $$
So the two speeds differ by 12 thousandths of a second in an answer that takes about 0.15 seconds.

*Now the spread.* The time of one person who presses a button for a sign changes from trial to trial, with a standard deviation of about 40 thousandths of a second [@woods2015]. That is the usual distance of one trial from the mean. Take $s = \qty{40}{ms}$ and $n = 20$ trials at each place. The standard error is the usual distance of a mean from the true value. For the difference it is
$$ E = s\sqrt{\frac{2}{n}} = \qty{12.6}{ms}. $$
The uncertainty is as large as the thing that is in question.
:::

You would need about 800 trials at each place to bring this down to 2 thousandths of a second. And there is a second problem, which no number of trials cures. The method needs the brain time to be the same for both places. If the toe is less familiar than the back, the difference holds some of that too, and it is not a time of the nerve.

The third reason is a matter of biology. A nerve has no single speed.

## Thick, thin, warm, cold

A nerve is a bundle of many fibres, and each fibre is the long arm of one [[neuron>|nerve cell]]. Some of these arms are wrapped in layers of fat and protein, called [[myelin>]]. The signal runs fast in them. Thick fibres are faster than thin ones: Volume F5 shows why for a fibre without a wrap. The largest fibres that lead to muscles reach 80 to 120 metres in a second [@bionumbersnerve].

::: evidence ev:a2-06-single-fibres (How fast is one fibre of a person?)
*Question.* Do touch and pain have the same speed in people?

*Method.* Saad Nagi and co-workers recorded from single fibres in healthy volunteers who had agreed. A fine metal needle went through the skin into a nerve of the leg or the arm. The delay between a weak shock at the spot of skin that a fibre serves and the signal at the needle gave the speed.

*Control.* Each fibre was first tested with a soft brush, with hairs of known force and with pressure that hurts. So the kind of the fibre was known before its speed.

*Result.* In the nerve below the knee, fibres for light touch had 34 to 40 metres in a second. A class of fibres that answers to painful pressure had 33.5 on average. Thin fibres without a wrap had about 1 [@nagi2019].

*Rules out.* One speed for the whole nerve. It also rules out the rule "pain is always slow".

*Open.* Only a few fibres of the thin kind had their speed measured here, and a needle finds thick fibres more easily than thin ones.
:::

Temperature matters as well. In 30 men the forearm was cooled until its skin had 17 instead of 33 degrees Celsius. The speeds of four sets of fibres fell by 5 to 10 metres in a second [@alayat2025]. The laboratory of Helmholtz had already seen the same with ice on the arm [@schmidgen2002].

One message, then, and many speeds. The slowest takes a second for the length of an arm, and the fastest gets from the toe to the back in a hundredth of a second. Is the wire the slow part of an answer? A ruler can tell you.

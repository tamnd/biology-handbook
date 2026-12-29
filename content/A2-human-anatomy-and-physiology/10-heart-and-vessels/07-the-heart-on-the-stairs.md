---
title: The heart on the stairs
---

You have missed the lift and run up four floors. At the top your heart hammers. You have measured the pulse in Volume F12, and it says how *often* the heart beats. But how much blood does it move now? Nobody can hold a jug under the aorta. In 1870 the German physiologist Adolf Fick had an idea that needs no jug [@roguin2020].

## Count the oxygen and get the blood

::: derivation der:a2-10-fick (Fick's idea) {lean="none: an application of conservation of oxygen to the flow of blood"}
1. In a minute the lungs give the blood a certain volume of oxygen. In a steady state this is what the body uses, $\dot V_{\mathrm{O}_2}$. It can be measured at the mouth.
2. Each litre of blood comes to the lungs with a content $C_\mathrm{v}$ of oxygen and leaves with a content $C_\mathrm{a}$. So each litre takes up $C_\mathrm{a} - C_\mathrm{v}$.
3. In a minute $\dot Q$ litres go through the lungs. Together they take up $\dot Q \, (C_\mathrm{a} - C_\mathrm{v})$.
4. No oxygen is lost, so the two amounts are equal:
$$ \dot V_{\mathrm{O}_2} = \dot Q \, (C_\mathrm{a} - C_\mathrm{v}), \qquad \dot Q = \frac{\dot V_{\mathrm{O}_2}}{C_\mathrm{a} - C_\mathrm{v}}. $$
:::

It is the trick of a clerk who has to find out how many buses came. If each bus takes 50 people and 250 people have left the station, there were 5 buses.

::: example ex:a2-10-fick-at-rest (A person at rest)
At rest the body uses \qty{250}{mL} of oxygen in a minute. Blood on its way out carries \qty{200}{mL} in each litre, and mixed blood on its way home \qty{150}{mL} (Chapter 9, Blood). Each litre has left \qty{50}{mL} behind. So
$$ \dot Q = \frac{\qty{250}{mL/min}}{\qty{50}{mL/L}} = \qty{5}{L/min}. $$
The sum with the oxygen gives what we got from the pulse and the stroke in @sec:harveys-count-of-the-blood. Two ways that share no measurement agree.
:::

The word *mixed* matters. The blood from a hard-working heart muscle comes back nearly empty, and the blood from the skin nearly full. Only in the right side of the heart are they stirred together. So the sample has to come from there, through a long thin tube in a vein. This is work for a hospital.

::: simulation sim:a2-10-flowfick (The output of the heart from oxygen) {sim=flowfick}
The program `flowfick` finds how much blood the heart moves in a minute, after an idea that Adolf Fick published in 1870 [@laszlo2004]. The numbers are round numbers for an adult at rest. The body takes up 250 mL of oxygen each minute. A litre of blood holds 200 mL of oxygen in the arteries and 150 mL in the mixed blood of the veins, so each litre leaves 50 mL behind. The output is 250 divided by 50, which is 5 litres each minute, or 71 mL for each of 70 beats. Then the program makes the three measurements 10,000 times, each with an error by chance of 2 percent, and writes the answers to `sims/A2/flowfick/out/`. Of 100 answers, 95 lie between 4.17 and 6.19 litres each minute. An error of 2 percent in two large numbers becomes 10 percent of their small difference. The seed of the random numbers is 20270101. This is a teaching model with round numbers. It is no medical instrument, and it gives no advice about the heart of a person.

*What it leaves out.* The use of oxygen and the flow are steady, and a real person must stay in one state for the whole measurement. The blood of the veins must be mixed blood from near the heart, because each organ takes its own share of oxygen. The errors here are by chance. A device that always reads too high gives an error that no repeat removes.

*What to change.* In the folder `sims`, run `go run ./A2/flowfick -uptake 2000 -venous 75 -rate 150`, a person who works hard. The output is 16 litres each minute, and each beat moves 107 mL. Then run it with `-error 1`. Before you look, say what happens to the width between the two ends.
:::

## Three factors

The use of oxygen is a product of three numbers: heart rate, stroke volume, and what each litre leaves behind. When it goes up, which of the three goes up?

::: evidence ev:a2-10-upright-bicycle (What rises from rest to full effort?)
*Question.* By how much do the rate, the stroke and the oxygen left behind grow?

*Method.* Michael Higginbotham and co-workers let 24 men pedal on a bicycle, sitting upright, from rest up to the hardest load that they could hold. They measured the oxygen at the mouth, the oxygen in the blood before and after the lungs, and the rate [@higginbotham1986].

*Control.* Each man is compared with himself at rest, in the same posture. To compare men of different size, the volumes are given for each square metre of body surface.

*Result.* The use of oxygen rose from 0.33 to \qty{2.55}{L/min}. The rate went from 73 to 167 beats a minute, the stroke from 41 to \qty{58}{mL} for each square metre, and the oxygen left behind from 58 to \qty{141}{mL} in each litre.

*Rules out.* That the heart answers the call by its rate only. The stroke grows too, and the tissues empty each litre further.

*Open.* All were men. How the stroke goes near the top differs between studies and between people.
:::

::: example ex:a2-10-three-factors (Which factor does the most?)
Divide each number at full effort by the one at rest:
$$ 167/73 = 2.29, \qquad 58/41 = 1.41, \qquad 141/58 = 2.43. $$
Their product is $2.29 \times 1.41 \times 2.43 = 7.85$, and the use of oxygen itself went up by $2.55/0.33 = 7.7$ times. The small difference comes from means and rounding. The rate and the oxygen left behind do most of the work, and the stroke helps.
:::

@fig:a2-10-stairs draws the output as an area: the rate across and the stroke up. From rest to full effort the area grows from 3.0 to \qty{9.7}{L/min} for each square metre, more than three times.

::: figure fig:a2-10-stairs {fig=a2-10-stairs width=1 alt="Panel a: two rectangles from the same corner. Across is the heart rate in beats a minute, up is the stroke volume in millilitres for each square metre of body surface. The small rectangle for rest is 73 wide and 41 high, with the area 3.0 litres a minute. The large one for full effort is 167 wide and 58 high, with the area 9.7. Panel b: two bars for one litre of arterial blood. At rest 58 millilitres of oxygen are left behind, and at full effort 141."}
Twenty-four men on a bicycle, at rest and at full effort [@higginbotham1986]. (a) Output as an area, rate times stroke, for each square metre of body surface. (b) The oxygen that each litre of blood leaves in the body.
:::

Where does the larger stroke come from? The heart cannot send out what does not come home. The muscles of the leg squeeze their veins at each step and send blood up. The arterioles of the working muscles open, so the resistance falls. More blood comes to the right atrium, the ventricles are stretched more, and they throw harder. And the nerves let go of the first rein and pull the second. Pump, taps and veins change together.

## A heart that trains

What happens after some weeks of practice? Robert Spina and co-workers let six women and six men of about 25 years train for 12 weeks. The largest output went from 18.1 to \qty{20.2}{L/min}. The largest stroke went from 97 to \qty{113}{mL}, while the highest rate fell a little, from 185 to 180 beats a minute [@spina1992]. So all of the gain came from the stroke. Twelve people are a small group.

It is the same change that makes the slow pulse at rest in @ex:a2-10-slow-pulse. Before you begin with hard training after an illness, or if you ever get pain in the chest on the stairs, ask a doctor.

::: check chk:a2-10-fick-in-a-run
A runner uses \qty{2.4}{L} of oxygen in a minute. Each litre of blood leaves \qty{150}{mL} behind. What is the output of the heart?
:::

::: check chk:a2-10-if-only-the-rate
Suppose that the stroke and the oxygen left behind did not change at all. How high would the rate have to be for the \qty{2.55}{L/min} of the 24 men?
:::

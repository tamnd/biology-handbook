---
title: A ruler that falls
---

A cup slides from the edge of the table. You see it, and your hand goes out. Sometimes you have it, and sometimes you have the pieces.

How long does it take from the moment when you see something to the moment when your fingers close? This is the *reaction time*. You need no instrument with a needle for it.

## A ruler is a clock

Near the ground all things fall alike as long as the air does not matter. After a time $t$ from rest they have fallen by

$$ d = \tfrac{1}{2} g t^2, \qquad \text{so} \qquad t = \sqrt{\frac{2d}{g}}. $$

Here $g$ is the acceleration of a falling body, \const[3]{g}. In words: four times the distance means twice the time. If a partner lets a ruler fall between your fingers and you catch it, the mark at your fingers gives $d$, and the formula gives $t$.

::: example ex:a2-06-ruler-clock (From centimetres to seconds)
You catch the ruler at $d = \qty{0.20}{m}$. With $g = \qty{9.81}{m/s^2}$ the time is
$$ t = \sqrt{\frac{2d}{g}} = \qty{0.202}{s}. $$
At $h = \qty{0.21}{m}$ it would be
$$ T = \sqrt{\frac{2h}{g}} = \qty{0.207}{s}. $$
So one centimetre more is 5 thousandths of a second here. That is fine enough.
:::

One millisecond, written ms, is a thousandth of a second. You will need it from here to the end of the chapter.

## What takes so long?

Take the way from the eye to the back of the brain, down the cord and out to the hand as about \qty{0.9}{m}. At \qty{60}{m/s} the trip takes \qty{15}{ms}. That is less than a tenth of your time. Where is the rest?

A small part goes to the muscles, which need some hundredths of a second to build up a pull. Some goes to the eye, because its cells answer to light through a chain of chemical steps. The largest part is in the brain: Helmholtz put it at about a tenth of a second [@schmidgen2002]. The signal passes from group to group of nerve cells, and each waits for enough signals before it sends its own.

So the wires are fast, and what stands between the wires is slow.

A large study shows what to expect from people. In California 1,469 adults between 18 and 65 years pressed a button when they saw a sign on a screen. The mean was \qty{231}{ms}. Without the delay of screen and mouse it was \qty{213}{ms}. The means of different people had a standard deviation of \qty{28}{ms}. The single trials of one person had \qty{40}{ms} [@woods2015].

So one person differs from trial to trial more than people differ from each other, and a single catch says next to nothing about you. That is why the lab below asks for twenty. In a study with the falling ruler itself, 903 adults in Sri Lanka took part, and 95 in 100 caught it within \qty{40}{cm} [@rajapaksha2023].

## Twenty catches

::: lab lab:a2-06-falling-ruler (How fast is your hand?) {kind=home kit=kitchen hazard=1 minutes=40 days=1 replicates=20 people=others control="holds in which the ruler is kept still for ten seconds, so that a guess shows itself"}
*Question.* How long does your hand need to answer your eye, and how much does this time change from catch to catch?

*Your prediction.* Write down a distance in centimetres for the mean. Will your last ten catches be better than your first ten?

::: safety
This lab is for people who are well. Use a light ruler of wood or plastic with round corners, and none of metal. Wear shoes, sit at the edge of a table, and keep your face away from the ruler. Stop when your hand or your back hurts. Your partner has to agree, may stop at any time, and decides who sees the numbers. The result is no test of health, and no judgement of a person.
:::

*You need.* A ruler of \qty{30}{cm} or, better, \qty{40}{cm}, a partner, paper and pencil.

*Steps.*

1. Sit with your forearm on the table and your hand over the edge. Hold thumb and forefinger \qty{2}{cm} apart. The partner holds the ruler from above, so that the zero is level with the top of your thumb.
2. Look at the ruler and not at your partner's face. The partner says "ready", waits between two and six seconds, a different time in each round, and lets go without a word.
3. Close your fingers as soon as you see the ruler fall. Read the mark at the top of your thumb to the nearest centimetre.
4. Do three rounds that do not count. Then do twenty that do, and write each number in its place, also the bad ones.
5. *The control.* In four of the rounds, chosen by the partner beforehand with a coin and kept secret, the ruler is held still for ten seconds. If your fingers close, you guessed. Write that down.
6. Change places. Each person has a table.

*From the numbers to an answer.* Turn each distance into a time with the formula or with the ruler of @fig:a2-06-ruler. Calculate the mean and the standard deviation of the twenty times. Divide the standard deviation by $\sqrt{20}$, and you have the standard error of your mean. Then compare the mean of the first ten with that of the last ten.

*What could be wrong.* A catch below \qty{10}{cm} is nearly always a guess, because it leaves less than \qty{143}{ms}. The control tells you how often you guess. If the partner moves the fingers before letting go, you answer to that and not to the ruler. A ruler that you miss gives no number at all: write "missed", because leaving it out makes you look faster than you are.

*What next?* Close your eyes and let the partner say "now" at the moment of letting go. Which sense is first?
:::

Nobody has tried this lab yet with our kit. So @fig:a2-06-ruler shows an example with made-up numbers. The catches were at 26, 19, 23, 15, 22, 20, 31, 18, 24 and 21 centimetres, and then at 17, 25, 20, 28, 22, 16, 21, 23, 19 and 24.

::: figure fig:a2-06-ruler {fig=a2-06-ruler width=1 alt="Panel a: a hand with thumb and forefinger apart, seen from the side, and a ruler of 40 centimetres above it. The ruler has marks in centimetres on one side and times on the other: 101 milliseconds at 5 centimetres, 143 at 10, 175 at 15, 202 at 20, 226 at 25, 247 at 30. The steps in time get smaller as the steps in length stay the same. Panel b: twenty dots for twenty trials, with times between 175 and 251 milliseconds, a line at the mean of 209 and a band from 190 to 229."}
(a) The ruler as a clock. Equal steps in length are unequal steps in time. (b) Twenty catches, an example with made-up numbers. The line is the mean, and the band reaches one standard deviation to each side.
:::

::: example ex:a2-06-twenty-catches (What twenty numbers say)
*Read.* The twenty distances add up to \qty{434}{cm}, so the mean is \qty{21.7}{cm}. After each is turned into a time, the mean is \qty{209}{ms} and the standard deviation \qty{19}{ms}.

*How sure is the mean?* With $s = \qty{19}{ms}$ and $n = 20$ the standard error is
$$ E = \frac{s}{\sqrt{n}} = \qty{4.2}{ms}. $$
So the mean is known to within about \qty{8}{ms} on each side, and a single catch is not.
:::

::: check chk:a2-06-who-is-faster
Lan has a mean of \qty{205}{ms} and Minh one of \qty{211}{ms}, both from 20 catches with a standard error of \qty{4}{ms}. May Lan say that she is faster?
:::

You know now that the way over the brain costs about a fifth of a second. For a cup that slides from the table this may be enough. For a foot that slips on a stair it is too long. To see where a shorter way could be, you need the map.

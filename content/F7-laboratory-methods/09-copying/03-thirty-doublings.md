---
title: Thirty doublings
---

Put one card on the table and take a die. For each card you throw once. If the number is even, the card gets a twin. If it is odd, it stays single and waits for the next round. How long is the row of cards after four rounds, in the mean?

That is a tube in a copying machine. Not each molecule is copied in each round. A primer may miss it, the enzyme may fall off halfway, or the round may end too early. So every molecule has a *chance* to be copied, and we call it $p$. At $p = 1$ all goes well. At $p = 0$ nothing happens.

## The rule of the copies

What can you expect after $n$ rounds? One tube is a matter of luck. So think of a great many equal tubes and take the mean of their numbers. This mean is the *expected number*.

::: proposition prop:f7-09-expected-copies (The expected number of copies)
A tube holds $N$ molecules. In each round each molecule is copied with the same chance $p$, a number from 0 to 1, and the molecule that was copied stays in the tube. The chance of a molecule does not depend on how many others there are. Then the expected number of molecules after $n$ rounds is $N(1+p)^n$.
:::

::: proof
*One molecule, one round.* After the round it counts as 2 with chance $p$, and as 1 with chance $1-p$. In the mean that is $2p + 1(1-p) = 1 + p$.

*Many molecules, one round.* Let the tube hold $M$ molecules at the start of a round. Each of them turns into $1+p$ in the mean, and means add. So the tube holds $M(1+p)$ in the mean at the end.

*Many tubes, one round.* The tubes may differ in $M$. Each is multiplied by $1+p$ in the mean, so the mean over all tubes is multiplied by $1+p$ too.

*Many rounds.* At the start each tube holds $N$. After the first round the mean is $N(1+p)$, after the second $N(1+p)(1+p)$, and so on. After $n$ rounds the factor $1+p$ stands there $n$ times.
:::

The factor $1+p$ is a number from 1 to 2. Many papers call $p$ the *efficiency* and give it in percent.

::: example ex:f7-09-thirty-rounds (Thirty rounds at two chances)
Start with one molecule. When each is copied in each round, $p = 1$, there are $(1+1)^{30} = 1073741824$ after 30 rounds. With $p = 0.9$ there are
$$ (1+0.9)^{30} = 2.30 \times 10^8. $$
The first number divided by the second is
$$ \frac{1073741824}{2.30 \times 10^8} = 4.7. $$

*The common slip* is to say: ten percent less in $p$, so ten percent less in the tube. But the loss comes in each round and hits all that follow. A small difference in $p$ becomes a factor of almost five.
:::

@fig:f7-09-thirty-rounds draws both cases.

::: figure fig:f7-09-thirty-rounds {fig=f7-09-thirty-rounds width=1 alt="Two graphs of the number of molecules against the round from 0 to 30, for p equal to 1 and p equal to 0.9. Panel a has a plain axis up to a thousand million: both curves lie flat until about round 24, then the first shoots up to 1.07 thousand million and the second reaches 0.23. Panel b has an axis on which each mark is a hundred times the one before: both are straight lines that slowly part, and end at 1.07 thousand million and 230 million."}
The same numbers twice, from the rule $(1+p)^n$. (a) On a plain axis nothing seems to happen for 24 rounds. (b) On an axis where each step multiplies, the growth is a straight line, and you can see that nothing special happens at round 24.
:::

Turned round, the rule lets you read $p$ from a published number.

::: example ex:f7-09-cetus (How good were the first copies?)
The paper of 1985 reports about 220,000 copies for each starting stretch after 20 rounds [@saiki1985]. We look for the $p$ with $(1+p)^{20} = 220000$. Take the twentieth root of both sides: $220000^{1/20} = 1.85$. So $p$ was about 0.85. In the mean, 85 of 100 molecules were copied in a round.
:::

## Luck comes early

The rule gives a mean. What does one single tube do?

Start with one molecule and $p = 0.9$. In one tube of ten the first round fails, and this tube stays a whole round behind for ever. When there are a million molecules, about 900,000 are copied, near enough each time. So nearly all the luck lies in the first rounds, when the tube holds a handful.

Theory gives the spread of such tubes. For many rounds the standard deviation divided by the mean is about $\sqrt{(1-p)/((1+p)N)}$. For $p = 0.9$ and one molecule this is $\sqrt{0.1/1.9} = 0.23$, and for ten molecules it is $\sqrt{0.1/19} = 0.073$. So tubes that start with one molecule differ by a quarter of their mean, and tubes that start with ten differ by 7 percent.

Before the copying there is another kind of luck: how many molecules got into the tube at all? If a tube should hold one molecule in the mean, many hold none, and some hold two or three. @sec:twenty-thousand-tiny-tubes turns this luck into a tool.

::: simulation sim:f7-09-cycles (Many tubes, copied by chance) {sim=cycles}
The program `cycles` copies each molecule with the chance $p = 0.9$ in each cycle and repeats this in 1,000 tubes. It writes the results to `sims/F7/cycles/out/`. From one molecule the tubes hold 231 million copies on average after 30 cycles, and $N(1 + p)^n$ gives 230 million. But the tubes differ: the poorest has 57 million and the richest 323 million. The spread is 21.9 percent of the mean. From ten molecules it is 7.2 percent, and from 1,000 it is 0.7 percent. A copy that is missed in the first cycles is missing in all later ones. The program also follows a tenfold dilution series up to $10^{10}$ molecules. A million molecules reach this threshold at cycle 14.35, and each tenfold dilution costs 3.59 cycles more. One molecule needs 35.91 cycles, with a spread of 0.43.

*What it leaves out.* A real enzyme tires and the building blocks run out, so real curves bend and end in a plateau. The chance $p$ changes from cycle to cycle and from piece to piece. The program makes no wrong copies. In a real series the tube with one molecule on average can also hold none or two.

*What to change.* In the folder `sims`, run `go run ./F7/cycles -p 1`. Each molecule is copied each time, all tubes are equal, and a tenfold dilution costs 3.32 cycles. Then run it with `-p 0.5`. Say first whether the lines of the series move closer together or farther apart.
:::

::: lab lab:f7-09-cards-and-die (Card copies with a die, from one card and from ten) {kind=home kit=kitchen adult=false hazard=0 minutes=40 days=1 replicates=5 control="a run without dice, in which each card gets a twin in each round, so that the right count is known" people=none organisms=""}
*Question.* You start five times with one card and five times with ten. Which of the two gives results that lie closer together, for their size?

*Predict.* Each card has a chance of one half in each round. Write down the length of the row that you expect after four rounds, from one card and from ten.

::: safety
There is no danger in cards and dice. Pick up all dice when you finish, for people slip on them and small children swallow them.
:::

*You need* about ten dice, a hundred small pieces of paper as cards, a pencil and a sheet for the numbers.

1. *The control first.* Lay down one card. In each of four rounds give each card a twin, with no dice. Count. If you do not get 16, the way you lay and count has a fault. Find it before you go on.
2. Now with luck. Lay down one card and throw one die for it. An even number gives it a twin.
3. In each round throw as many dice as there are cards. Count the even ones and add as many cards. Do four rounds and write down the length of the row.
4. Do this five times from one card.
5. Do it five times from ten cards. When you run out of dice, throw them twice.

*Look at the result.* Find the mean and the standard deviation of each five. Then divide each standard deviation by its mean. Which of the two shares is smaller?

*What could be wrong?* A die may lean to one side, and a card may be forgotten in the count. The control catches the second and not the first.
:::

What does the rule say? From one card you expect $1.5^4 = 5.06$ cards, and from ten cards ten times as many. One row in sixteen is still a single card after four rounds, for $0.5^4 = 0.0625$.

## When the doubling stops

$N(1+p)^n$ grows for ever, and a tube does not. After a while the building blocks and the primers become fewer, the enzyme has more templates than it can serve, and finished strands find each other before a primer can sit down. So $p$ gets smaller from round to round, and the curve bends and becomes flat. This flat part is the *plateau*.

The proposition assumes one $p$ for all rounds. It speaks of the climb, and not of the plateau. Keep this in mind, for the next section needs it.

::: check chk:f7-09-two-tubes
Tube A starts with 100 molecules and $p = 0.8$. Tube B starts with 10 molecules and $p = 1$. (a) Which one holds more after 20 rounds? (b) After how many rounds are they equal? Try 21, 22 and 23. (c) What does this mean for a comparison of two different stretches of DNA?
:::

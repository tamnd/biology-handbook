---
title: A key in the field
---

More visitors came to the garden of the example notebook in that hour. One was brown and stout, and one was as furry as a small bear. The writer had a list for each, and opened a key.

In Volume A1 you built a key for ten animals. An **identification key** is a list of questions about marks, in which each answer leads to the next question or to a name. The longest path tells how many questions you may have to answer, and a key knows only the species that are in it.

## Six visitors, five steps

Here is a small key for six common insects of that garden. A key for a street in Huế would hold other names and work in the same way. @fig:l5-05-key-walk draws it as a tree. The marks are from the pages of a nature recording site [@naturespothoverfly; @naturespotdronefly; @naturespotwasp; @naturespotcarder; @naturespotbumblebee].

1. Feelers are short stubs: go to 2. Feelers are long: go to 3.
2. Slim, with yellow bands: marmalade hoverfly, *Episyrphus balteatus*. Stout and brown, like a honey bee: drone fly, *Eristalis tenax*.
3. Almost bare, with a thin waist and black and yellow bands: common wasp, *Vespula vulgaris*. Hairy: go to 4.
4. Slender, with short thin hair: honey bee, *Apis mellifera*. Round, with a thick coat of fur: go to 5.
5. Back ginger all over: common carder bee, *Bombus pascuorum*. Black with yellow bands and a pale tail: buff-tailed bumblebee, *Bombus terrestris*.

::: figure fig:l5-05-key-walk {fig=l5-05-key-walk width=1 alt="A key drawn as a tree that grows to the right. Step 1, feelers: short stubs leads up to step 2, long leads down to step 3. Step 2, shape: slim with bands gives the marmalade hoverfly, stout and brown gives the drone fly. Step 3, body: almost bare gives the common wasp, hairy leads to step 4. Step 4, coat: thin gives the honey bee, thick leads to step 5. Step 5, back: ginger gives the common carder bee, bands give the buff-tailed bumblebee. The path to the carder bee is drawn thick, through steps 1, 3, 4 and 5."}
The key as a tree. The thick line is the walk of a furry visitor with a ginger back: steps 1, 3, 4 and 5.
:::

Follow the thick line in @fig:l5-05-key-walk. Long feelers, so go to 3. Hairy, so go to 4. A thick coat, so go to 5. The back is ginger. Four answers lead to the common carder bee. The brown visitor has short stubs and needs two answers. It is a fly.

How many species can so few questions keep apart?

::: proposition prop:l5-05-steps-of-a-key (Steps of a key)
Each step of a key has two answers, and each end holds one species. A key with $k$ two-way steps on each path separates at most $2^k$ species.
:::

::: proof
Count the places where a walker can stand. Before the first step there is one, the start, and $2^0 = 1$. A step leads from each place to one of two new places, so it at most doubles their number. After two steps there are at most $2 \times 2 = 4$ places, and after $k$ steps at most $2^k$.

After $k$ steps each path is at its end. So there are at most $2^k$ ends, and each holds one species.
:::

Our longest path has four steps, which could separate $2^4 = 16$ species, and the key has six. The program `keytree` of Volume A1 searches for the key with the shortest longest path. For six species that path has at least three steps, for $2^2 = 4$ is too few and $2^3 = 8$ is enough.

## When a step does not fit

Sooner or later both answers look wrong. There are four usual reasons. You did not see the mark. You do not know the word. Your animal is young, worn or of the other sex. Or its species is not in the key. @fig:l5-05-step-strip shows a way out in four steps.

::: mechanism mech:l5-05-no-fit (What to do when a step does not fit)
1. *Mark.* Stop, and put a sign at the step.
2. *Walk both.* Follow the first answer to its end, and then the second.
3. *Compare.* Read the full description at each end against your whole list, not against the last step only. Strike an end when a mark on your list says no.
4. *Stop at the shared name.* When two ends are left, write the name of the smallest group that holds both, and the mark that would settle it.

::: figure fig:l5-05-step-strip {fig=l5-05-step-strip width=1 alt="Four panels. Panel 1, mark: a fork in a path with a question mark at it. Panel 2, walk both: both branches of the fork are drawn thick, each to its end. Panel 3, compare: two end cards beside a list, one mark on the first card is crossed. Panel 4, shared name: the two ends sit inside one ring with the word Bombus."}
The same key, walked with care. In panel 3 one end may fall. If none falls, panel 4 is the answer.
:::
:::

Read the description at the end even when all steps fit. The white-tailed bumblebee, *Bombus lucorum*, is not in our key. It comes out at a wrong name, and nothing in the key warns you.

Some keys on a screen let you begin with any mark, and each mark strikes out the species that lack it. Such a *multi-access key* helps when your picture does not show the part that the first question asks for.

## Do keys lead to the right name?

::: evidence ev:l5-05-woodlouse-keys (Seventy-two students and one woodlouse each)
*Question.* How often does a beginner reach the right name, and does the form of the key matter?

*Method.* Each of 72 students got one live woodlouse and one of three keys: on paper, the same key on a screen with links, or a multi-access key. Chance decided who got what. Seventy-one of them had no experience [@morse1996].

*Control.* All had the same task, and all tried their key first on a woodlouse of another species.

*Result.* In all, 53 of 72 names were right. With the paper key 18 of 24 were right, with links 16, and with the multi-access key 19. The path mattered more. *Philoscia muscorum* lies behind 6 steps, and 20 of 24 students named it. *Armadillidium vulgare* lies behind 7, and 19 did. *Porcellio scaber* lies behind 11, and 14 did.

*Rules out.* That a beginner with a good key is right nearly every time.

*Open.* With 24 students each, 16 and 19 are too close to name a winner. The species also differ in more than the length of the path.
:::

This answers the first question of Predict: 4 of 24 failed on the path of 6 steps and 10 of 24 on the path of 11, which is $10 / 4 = 2.5$ times as many. Can the length explain so much? Suppose that a student gets each step right in 96 of 100 cases, wherever the step is.

::: example ex:l5-05-steps-add-up (Small errors on a long path)
All steps must be right, so multiply 0.96 by itself once for each step.

*Six steps.* $0.96^6 = 0.78$. The students reached $20 / 24 = 0.83$.

*Seven steps.* $0.96^7 = 0.75$. They reached $19 / 24 = 0.79$.

*Eleven steps.* $0.96^{11} = 0.64$. They reached $14 / 24 = 0.58$.

*What it means.* One number for all steps comes near to three results. A step that goes well 96 times in 100 sounds safe, but eleven of them lead one walk in three to a wrong name.
:::

::: check chk:l5-05-two-ends
You walk both ways at a doubtful step and reach the buff-tailed bumblebee and the honey bee. Your list says "thick fur, round". What do you do?
:::

## Ten minutes: a key for five things

Take five fallen leaves, five weeds at a wall or five shoes at a door. Write four questions, each with two answers, so that each thing has its own end. Ask for parts and not for impressions: "edge with teeth", not "looks rough". Give the key to somebody else and watch where they stop. That step needs better words. Work off the road, touch no plant that you do not know, and leave growing plants whole.

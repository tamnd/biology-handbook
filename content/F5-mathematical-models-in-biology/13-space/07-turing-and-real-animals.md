---
title: Turing and real animals
---

Turing did not claim that an animal works like this. The paper of 1952 calls its own model "a simplification and an idealization, and consequently a falsification" [@turing1952]. Many rules can make stripes. That one of them *can* does not show that a fish *does* use it. So what would convince you?

Four questions help, each harder than the one before.

1. Does the pattern keep its spacing when the body grows?
2. Does it repair itself in the way that the model says, when somebody disturbs it?
3. Which substances, or which cells, are the activator and the inhibitor?
4. Does the inhibitor spread faster, when it is measured in the living animal?

## A fish that adds stripes

Take the angelfish of the opening plate, *Pomacanthus semicirculatus*. A young one shorter than 2 centimetres has three stripes. At about 4 centimetres new ones appear between the old ones, and at 8 to 9 centimetres it happens again [@crampin2002]. In 1995 Shigeru Kondo and Rihito Asai followed a relative, the emperor angelfish *Pomacanthus imperator*. As it grows, its stripes move and join until the old distance is back [@kondo1995].

This answers the first question with yes. A plan with a fixed number of stripes would give broader stripes in a bigger fish. But the new stripes are thinner than the old ones, and the plain model does not make them so. It needs an addition, such as cells that move [@painter1999].

## Cut the pattern

Put the tip of your tongue on the roof of your mouth, behind the front teeth, and move it back. You feel ridges that lie across. A mouse has them too. They appear one after another in the embryo, at even distances. In 2012 Andrew Economou and co-workers used them for the second question. @fig:f5-13-palate-cut shows what they did.

::: evidence ev:f5-13-palate (Do ridges in the mouth keep their distance by themselves?)
*Question.* A new ridge of the palate appears next to an old one. Does the old ridge only forbid other ridges near it, or does the whole pattern make itself, as Turing's idea says?

*Method.* The team took the palate of mouse embryos and grew it in a dish. In some they cut right behind the second ridge and took the front part away, with its ridges. A stain showed the cells that switch on a gene which marks the ridges [@economou2012].

*Control.* Palates without a cut grew beside them. Each treatment was repeated at least four times.

*Result.* If a ridge only forbids, then the cut takes a no away, and a new line should appear along the cut. It did not. Branches grew out from the third ridge towards the cut. Uncut palates had none. A computer model with an activator and an inhibitor makes such branches.

*Rules out.* That the ridges are kept apart by a no from the older ridge and nothing else.

*Open.* Two kinds of signal molecules act like the activator and the inhibitor here. How fast each spreads was not measured, and more molecules may take part.
:::

::: figure fig:f5-13-palate-cut {fig=f5-13-palate-cut width=1 alt="Three panels, each a piece of palate with dark ridges across it, the front of the mouth on the left. Panel a, before: ridges 1, 2 and 3, and a dashed line right behind ridge 2 shows the cut. Panel b, expected if a ridge only forbids: ridges 1 and 2 are gone, ridge 3 is as it was, and a new straight line stands along the cut. Panel c, seen: ridges 1 and 2 are gone, there is no line along the cut, and three branches grow from ridge 3 towards the cut."}
The part on the left of the cut is taken away. What comes back? (b) is the guess of one idea, and (c) is what the mouse did. A drawing after the results of @economou2012, not to scale.
:::

The two ideas expect *different* pictures here. That is the strength of the test.

## Two substances in a fish embryo

For the third and fourth question the best-known pair is in the embryo of the zebrafish *Danio rerio*. Two signal proteins there tell cells to become the inner layers of the body. They switch themselves on, and they switch on proteins called Lefty, which block them. They are an activator and an inhibitor.

In 2012 Patrick Müller and co-workers measured how fast all of them spread, with proteins that glow [@muller2012].

| Protein | Part | $D$ in µm²/s |
| --- | --- | --- |
| Cyclops | activator | 0.7 |
| Squint | activator | 3.2 |
| Lefty1 | inhibitor | 11.1 |
| Lefty2 | inhibitor | 18.9 |

The inhibitors are faster, by a factor of 3.5 to 27. Case closed?

Then Katherine Rogers and co-workers took the inhibitor away. Fish embryos without any Lefty die. But when the embryos got a blocking drug that was the *same everywhere*, some of them grew up and had young [@rogers2017]. An even drug has no pattern and cannot leak from hill to hollow. So this embryo does *not* need a pattern that makes itself. The authors think that a first map, laid down in the egg by the mother, is enough. Lefty holds the signal at the right strength and makes the embryo safer against disturbance.

*Having the parts is not the same as using them so.*

## Stripes that need no diffusion

The adult zebrafish has blue and gold stripes. When some of the pigment cells are removed with a laser, one sees what their neighbours do. Akiko Nakamasu and co-workers found that black and yellow cells push each other out at short range, while over a longer range the yellow ones help the black ones to live [@nakamasu2009]. Near and far, with opposite signs: that is the *logic* of Turing. But part of the message goes along thin arms that one cell stretches out to touch another [@eom2015]. An arm is not a substance that wanders.

So the mathematics may be right when the word *diffusion* is wrong. What counts is that help and hindrance reach different distances.

And some stripes are not made in this way at all. The embryo of the fly *Drosophila melanogaster* has seven stripes of one gene's product. Yet a piece of DNA of about 480 letters makes stripe number two and no other [@small1992]. It reads the concentrations of other proteins at each place, like an address. In 1989 Michael Akam gave the news a title that people still quote: "Making stripes inelegantly" [@akam1989].

## Where this leaves us

Was Turing right? The idea is right as mathematics and in a dish of chemicals. In animals the ridges of the palate speak for it, and so does the spacing of the hairs of a mouse, where one family of molecules acts as activator and another as inhibitor [@sick2006]. The early zebrafish embryo and the fly speak against it. For most stripes and spots the substances are unknown, and the question is open. The volumes on development take it up again as the [[turing-pattern>]].

::: check chk:f5-13-which-question
A new study shows stripes in the skin of a gecko and a computer picture with two substances that looks the same. Which of the four questions has it answered? Which experiment do you propose next?
:::

::: check chk:f5-13-even-drug
Why does it matter that the drug in the zebrafish study was the same everywhere? What would Turing's idea have led you to expect?
:::

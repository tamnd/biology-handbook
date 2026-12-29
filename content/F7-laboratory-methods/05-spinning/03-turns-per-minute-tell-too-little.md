---
title: Turns per minute tell too little
---

Two rotors lie on a bench. One fits in your palm. For the other you need both arms. Both have a sticker: "10,000 turns per minute". Two students follow the same line of a paper, one with each rotor, and they get different pellets. Neither made a mistake.

## Two rotors at one speed

The bottom of a tube is \qty{5}{cm} from the axis in the small rotor and \qty{15}{cm} in the large one, as in @fig:f7-05-two-rotors. Put both in the rule of the last section:

- small rotor: $1.118 \times 10^{-5} \times 5 \times 10000^2 = 5590$ times gravity;
- large rotor: $1.118 \times 10^{-5} \times 15 \times 10000^2 = 16770$ times gravity.

Three times the radius gives three times the force. A grain on the wider circle must be bent round a longer way in the same time. So the number of turns says nothing until you know the radius. A paper that prints only "10,000 rpm" (turns per minute) keeps half of the information to itself.

::: figure fig:f7-05-two-rotors {fig=f7-05-two-rotors width=1 alt="Two rotors seen from above, drawn to one scale, both at 10,000 turns per minute. The small one has six tubes that end 5 centimetres from the axis, and 5,590 times gravity. The large one has eight tubes that end 15 centimetres from the axis, and 16,770 times gravity."}
Two rotors at the same number of turns, drawn to one scale. The force at the end of a tube is three times as large on the right.
:::

To get the large force in the small rotor, the square of the turns must be three times larger. So you need $10000 \times \sqrt{3} = 17320$ turns per minute.

The radius changes inside one tube too. Say that the surface of the liquid is \qty{5}{cm} from the axis and the bottom is \qty{9}{cm} from it. At 10,000 turns per minute the force is 5,590 times gravity at the top and 10,060 at the bottom. Some papers give the largest one, some the mean, and a careful paper says which. A factor of nearly two can hide here.

So this is what a reader asks to see: the relative force, the place in the tube where it holds, and the time. The name of the rotor helps, because its maker has printed the radius.

## A number that belongs to the particle

Divide the speed of a particle by the acceleration, and you get a number that no longer depends on the rotor.

::: definition def:f7-05-sedimentation-coefficient (Sedimentation coefficient) {lean="none: a quotient of two measured quantities"}
The **sedimentation coefficient** of a particle in a liquid is its speed divided by the acceleration of the turning rotor:
$$ s = \frac{v}{\omega^2 r}. $$
Its unit is a time. For small particles one uses the *svedberg*, with the sign S: one svedberg is $10^{-13}$ seconds.
:::

A large $s$ means "arrives early". For a ball, @eq:f7-05-settling-speed tells what is in it: $s = d^2(\rho_\mathrm{p} - \rho)/(18\eta)$. So size enters as a square again, and the liquid counts too. The same particle has another $s$ in thick sugar water than in thin salt water.

You have met this unit perhaps without knowing it. The [[ribosome>]] of a yeast cell is called the 80S ribosome [@benshem2011]. The name is a speed: it settles with 80 svedbergs. Whole mitochondria from the liver of a rat (*Rattus norvegicus*) have about 10,000 svedbergs, measured in sugar water [@deduve1975].

::: example ex:f7-05-how-long (How long until all have arrived?)
A tube holds \qty{5}{cm} of liquid. The rotor gives 10,000 times gravity, and we take this force for the whole tube. How long do mitochondria need for the full way, and how long do ribosomes need?

*Mitochondria.* The speed is $s$ times the acceleration:
$$ v = \qty{1.0e-9}{s} \times 10000 \times \const{g} = \qty{9.8e-5}{m/s}. $$
For \qty{0.05}{m} they need 510 seconds, which is 8.5 minutes.

*Ribosomes.* Their coefficient is $10000/80 = 125$ times smaller, so the time is 125 times longer, almost 18 hours. At 100,000 times gravity it falls to a tenth, less than two hours.

:::

These times are the plan of the next section. A weak spin brings down the large things and leaves most of the small ones. Then one spins the clear liquid harder.

::: simulation sim:f7-05-spin (Three sizes on the way to the pellet) {sim=spin}
The program `spin` follows balls of three sizes in a turning tube, from the first second to the pellet. At each moment the push of the rotor and the friction of the liquid balance, and this gives the speed of the ball. The numbers are made up: diameters of 5, 1 and 0.1 µm, and a liquid whose middle is 8 cm from the axis. It writes the course to `sims/F7/spin/out/`. At 3,000 turns per minute the relative force in the middle is 805 times gravity. After 10 minutes the pellet holds all large balls, 48.9 percent of the middle ones and 0.5 percent of the small ones. The last middle ball needs 21.8 minutes. Twice the speed gives 3,221 times gravity, and the same ball is down after 5.46 minutes, a quarter of the time. The pellet with all the large balls also holds smaller ones that started near the bottom. It is richer in one kind, and it is not pure.

*What it leaves out.* A real rotor needs time to reach its speed and to stop. In many rotors the tube is tilted, and a particle meets the wall first. Real particles are not balls of one size. In a thick mixture they get in the way of each other. The smallest also spread by diffusion, which works against a pellet.

*What to change.* In the folder `sims`, run `go run ./F7/spin -radius 16`. The turns per minute are the same, and the relative force is now 1,610. The pellet then has 92.4 percent of the middle balls after 10 minutes. Then run it with `-minutes 0.25`, and say before you look which of the three sizes a spin of 15 seconds can bring down.
:::

## Why the lid stays shut

A rotor at full speed holds much energy, and it must be balanced. Think of two tubes on opposite sides, one of them \qty{1}{g} heavier. At 100,000 times gravity this gram pulls at the axis like a mass of \qty{100}{kg}, first to one side and then to the other, many hundred times in a second. So tubes stand opposite each other with equal masses, the lid stays locked until the rotor rests, and each rotor has a highest speed and a book of its past runs. Metal gets tired. On 16 December 1998 a large aluminium rotor in a laboratory in the United States broke about an hour into its run. Pieces went through the door of the machine, into walls and through four windows. Nobody was hurt [@pennrotor]. How a laboratory thinks about such risks is told in Chapter 4, Safe and correct.

::: check chk:f7-05-which-line
Which of these lines lets another laboratory repeat the spin, and what is missing in the others? (a) "10 min at 12,000 rpm". (b) "10 min at 12,000 g, at the bottom of the tube". (c) "at full speed in the small machine".
:::

::: check chk:f7-05-double-turns
A spin at 5,000 turns per minute needs 40 minutes to bring down a certain particle. How long does it take in the same rotor at 10,000 turns per minute? What do you assume?
:::

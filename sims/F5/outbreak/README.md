# outbreak

The simulation of F5, Chapter 10. A common infection goes through a town. Why does it stop before all people have had it?

## The model

With S susceptible, I infected and R recovered people, N in all:

    dS/dt = -beta S I/N
    dI/dt = beta S I/N - gamma I
    dR/dt = gamma I

This is the textbook model, from W. O. Kermack and A. G. McKendrick (1927, doi:10.1098/rspa.1927.0118). The number R0 = beta/gamma is the mean number of people whom one infected person infects when nearly all others are susceptible. When R0 is above 1 and few people are infected at the start, the final share z of people who have been infected obeys

    z = 1 - exp(-R0 z)

The program solves the three equations with the rule of Runge and Kutta in `lib/ode` and follows them until the outbreak is over. It does not use the equation for z, and it compares the two.

The numbers are made up and belong to no disease: beta = 0.5 and gamma = 0.25 for each day, so an infection lasts 4 days on average and R0 is 2. The town has 10,000 people, and 1 is infected at the start. There is no chance in the model, so there is no seed.

## Run

```sh
cd sims
go run ./F5/outbreak -out F5/outbreak/out
```

Flags: `-beta` (0.5), `-gamma` (0.25), `-people` (10000), `-infected` (1), `-immune` (0, the share that is immune from the start), `-days` (120) and `-out`. With no `-out`, the program prints one line.

## Output

- `course.csv`: the three groups and the new infections, for each half day.
- `final.csv`: the final share by the formula and by the run, and the peak, for R0 from 0.5 to 5.
- `immune.csv`: the same against the share of people who are immune from the start, from 0 to 0.7.
- `summary.json`: the main numbers.

In the end 79.68 percent of the people have been infected, and 2,032 people never are. The peak is on day 36, with 1,535 people infected at once. At that time 5,008 people are still susceptible, close to N/R0 = 5,000. From then on each infected person infects fewer than one other, but 2,976 more people are infected before the outbreak is over. When half of the people are immune from the start, the outbreak does not grow.

## Tests

The tests have no chance in them.

- The final share of the run agrees with the exact equation for its start within 1e-6, for eight values of R0 from 0.5 to 5, with and without immune people.
- With fewer and fewer people infected at the start, the final share goes to 0.7968121 for R0 = 2, the solution of z = 1 - exp(-R0 z).
- For R0 of 1 or less, this equation has no solution above zero. For R0 = 1.001 the solution is about 2 (R0 - 1) = 0.002.
- At the peak the susceptible share is 1/R0, and the infected share is the exact one within 1e-4.
- The three groups add up to all people within 1e-12, and no group goes below zero.

## Things to change

- Run `-immune 0.3`. Of all people 35.8 percent are infected, not 79.7, and the peak falls from 1,535 to 318 people. So those who are not immune are safer too.
- Run `-immune 0.6`. The outbreak ends after 5 infections, counting the first.
- Run `-beta 0.225`. R0 is 0.9, and 10 people are infected in all.
- Run `-beta 1 -gamma 0.5`. R0 is still 2, and so the final share stays at 79.68 percent. The peak comes on day 18, twice as early.

## What the model leaves out

Any two people meet with the same chance. In a real town people have homes, schools and friends, and some meet many more people than others. People do not change what they do when they see that others are ill. Nobody is born, dies, moves in or loses immunity. There is no time between the infection and the day on which a person can infect others. There is also no chance: with 1 infected person, a real outbreak often ends by luck, also with R0 above 1.

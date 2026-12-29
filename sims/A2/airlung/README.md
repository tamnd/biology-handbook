# airlung

The simulation of A2, Chapter 12. How much oxygen is there at the end of the way in, in the alveoli of the lung? And what is left of it on a high mountain?

This is a teaching model. It is no medical instrument: do not use it to judge a measurement on a person or to plan a climb.

## The model

Dry air has the pressure P, and the share F of it is oxygen. On the way in, the air takes up water vapour of 47 mmHg, the vapour pressure of water at 37 °C. In the alveoli the blood takes oxygen away and brings carbon dioxide. The quotient R is the carbon dioxide that comes for each oxygen that goes. The short rule of the textbooks is

    alveolar oxygen = F (P - 47) - CO2/R

When R is below 1, less gas comes than goes. The nitrogen that stays is then squeezed a little, and so is the oxygen. The full rule counts this:

    alveolar oxygen = F (P - 47) - CO2 (F + (1 - F)/R)

It goes back to Fenn, Rahn and Otis (1946; `fenn1946` in `refs/`). The program prints both, and its files and checks use the short rule unless the name of the column says otherwise.

The pressure of the air at a height of h kilometres is exp(6.63268 - 0.1112 h - 0.00149 h²) mmHg, after West (1996; `west1996`). It holds within 1 percent for many high places within about 30 degrees of the equator, and it does not hold in the far north.

There is no chance in the model, so there is no seed.

## Run

```sh
cd sims
go run ./A2/airlung -out A2/airlung/out
```

Flags: `-pressure` (760), in mmHg; `-height`, in metres, in place of the pressure; `-oxygen` (21), in percent of dry air; `-co2` (40), the carbon dioxide in the alveoli in mmHg; `-quotient` (0.8); and `-out`. With no `-out`, the program only prints its result.

## Output

All pressures are in mmHg. An empty place says that the rule gives no pressure above zero.

- `result.txt`: the text that the program prints.
- `heights.csv`: from sea level to 9,000 m, the pressure of the air, of oxygen in dry air, in the windpipe and in the alveoli, with 40, 30, 20 and 10 mmHg of carbon dioxide.
- `carbon.csv`: alveolar oxygen for 5 to 80 mmHg of carbon dioxide, after both rules.
- `summary.json`: the main numbers.

| Place, at sea level | Oxygen |
| --- | --- |
| Dry air | 159.6 mmHg |
| Windpipe, warm and wet | 149.7 mmHg |
| Alveoli, short rule | 99.7 mmHg |
| Alveoli, full rule | 101.8 mmHg |

So there are about 100 mmHg in the alveoli.

## Tests

The tests have no chance in them.

- Worked by hand: 0.21 x (760 - 47) = 149.73 and 40/0.8 = 50, so 99.73 mmHg are left. Hendrix and Burns (2024; `hendrix2024`) print 99.7 for the same numbers.
- A lung as a bag of mixed gas, solved with `lib/ode` from the flows of oxygen, carbon dioxide and nitrogen, comes to the full rule by itself. The two agree within 1e-9 mmHg for all cases that leave some oxygen, with three pressures of the air, three shares of oxygen, three values of carbon dioxide and four quotients. The three gases together fill the pressure that water vapour leaves.
- The short rule leaves out F x CO2 x (1 - R)/R, which is 2.1 mmHg at sea level and nothing when R is 1.
- The summit of Everest: the equation of the heights gives 252.7 mmHg of air at 8,848 m, and 253 were measured. With the 7.5 mmHg of carbon dioxide measured there and a quotient of 0.85, the full rule gives 34.7 mmHg of oxygen. West and co-workers (1983; `west1983a`) give 35.
- Less air, more carbon dioxide or a smaller quotient leaves less oxygen.

## Things to change

- Run `-height 3000`. The air has 536.8 mmHg, and 52.9 mmHg of oxygen are left in the alveoli.
- Run `-height 3000 -co2 30`. A person who breathes more has less carbon dioxide, and now 65.4 mmHg are left.
- Run `-height 8848`. The rule gives a number below zero: nobody can live there with 40 mmHg of carbon dioxide. Then add `-co2 7.5 -quotient 0.85`, and 34.4 mmHg are left.

## What the model leaves out

All alveoli are alike and get the same share of air and of blood. In a real lung they differ, and so the blood of the arteries has a little less oxygen than the alveoli. The model is a mean over many breaths, and the real value goes up and down with each breath. You give it the carbon dioxide, and it does not say how much a person must breathe for this value. It knows nothing about haemoglobin, so it does not say how much oxygen the blood carries.

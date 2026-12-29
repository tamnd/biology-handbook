# strip-scale

A simulation of E4, Chapter 1. If the whole history of the Earth lies on a paper strip of ten metres, where does each event go?

## The model

The strip starts with the Earth, 4,540 million years ago, and ends today. Equal times have equal lengths, so an event t million years ago lies at the distance

    length x t / 4,540

from the end. One millimetre is 454,000 years, one centimetre is 4.54 million years, and 300,000 years are 0.66 mm. There is no chance in this program.

The default events are the starts of the main units of the International Chronostratigraphic Chart, version 2026/06 (`refs/ics2026.yaml`), with their ranges where the volume gives one. The chart starts the Hadean at 4,567 million years, with the oldest solid grains of the Solar System. That is before the start of the strip, so the list has the Earth at 4,540.

## Run

```sh
cd sims
go run ./E4/strip-scale -out E4/strip-scale/out
go run ./E4/strip-scale "the asteroid=66" 0.3
```

The second line gives events of your own, as an age in million years or as name=age. Write the flags first. Flags: `-length` (10), in metres; `-earth` (4540), the time that the strip stands for, in million years; and `-out`. The program prints its table, and with `-out` it also writes the files.

## Output

- `strip.csv`: each event with its age and range, its distance from the end in millimetres and from the start in metres.
- `summary.json`: the main numbers.

| Event | Million years ago | From the end |
| --- | --- | --- |
| the Earth forms | 4,540 | 10 m |
| Proterozoic starts | 2,500 | 5.51 m |
| Cambrian starts | 538.8 | 1.19 m |
| Triassic starts | 251.902 | 55.5 cm |
| Paleogene starts | 66 | 14.5 cm |
| Quaternary starts | 2.58 | 5.68 mm |
| 300,000 years ago | 0.3 | 0.661 mm |
| Holocene starts | 0.0117 | 0.0258 mm |

The range of a date has a length too: 0.6 million years at the start of the Cambrian are 1.32 mm.

## Tests

- 300,000 years are 0.66 mm, and in fractions exactly 150/227 mm.
- The other lengths that the volume prints: 454,000 years in a millimetre, the Cambrian 1.19 m and the end of the Mesozoic 14.5 cm from the end.
- Ten million years have the same length wherever they lie, and a strip of twice the length doubles each distance.
- The lengths between the marks of the default list add up to 10 m.
- The time before the Cambrian takes 88 percent of the strip.

## Things to change

- Run `-length 4540`. The strip is now a walk of 4.54 km, and one metre is one million years. The last 300,000 years are 30 cm.
- Run it with `"a life of 80 years=0.00008"`. On the strip of ten metres that life is 0.176 micrometres long.
- Run `-earth 538.8 -length 10`. The strip now holds only the time since the start of the Cambrian, and all later marks move apart.

## What the model leaves out

The strip shows when something happened, and not how well we know it. A mark is a point, but a period starts at a date with a range, and the range can be wider than a pencil line.

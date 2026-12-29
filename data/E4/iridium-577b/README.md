# Iridium in Hole 577B

Iridium in 1 cm slices of sea floor ooze across the boundary between the Cretaceous and the Paleogene, from one core of the Deep Sea Drilling Project. The hole is on Shatsky Rise in the north-west Pacific, at 32 degrees 26 minutes north and 157 degrees 43 minutes east, under 2,675 m of water. The ship drilled it on 25 May 1982.

The values come from the printed Table 1 of Michel and co-workers, 1985 (`refs/michel1985.yaml`). They were copied by hand and read twice against the image of the page. No value was read from a graph.

- The 50 rows stand for all 77 samples of the table: 43 rows are single slices of 1 cm, and 7 rows are values that the paper prints for several samples together.
- Depth is in centimetres below the top of a section of the core. A larger depth means an older slice.
- `ir_ppb` is iridium in parts per billion by mass, and `error_ppb` is one standard deviation.
- The authors put the boundary at 72 cm in Section 4, from microscopic fossils of plankton and not from the iridium.

`python fetch.py --check` compares the extract with the script. It needs no network.

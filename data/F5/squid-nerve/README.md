# The squid nerve of 1952

This set has the model of Hodgkin and Huxley as BioModels keeps it, the measured gates of one squid axon, and the spikes that the authors computed. F5, Chapter 11 uses it in the lab "Run the squid" and in its figures.

| File | What it holds | From where |
| --- | --- | --- |
| `extract/BIOMD0000000020_url.xml` | The model in SBML, byte for byte | BioModels, 30,782 bytes |
| `extract/constants.csv` | The constants, in the old sign of the file and in the sign of the chapter | read by `fetch.py` from the SBML file |
| `extract/gates.csv` | The gates n, m and h of axon 17 at 12 held voltages, at 6 to 7 °C | Tables 1 and 2 of the paper, typed |
| `extract/spikes.csv` | Peak, undershoot and greatest rise of the computed spikes | Table 4 of the paper, typed |

**The sign.** The paper of 1952 counts a change toward a less negative inside as negative. The SBML file keeps this old sign: its sodium voltage is -115 mV. The chapter turns the sign round, so sodium is at +115 mV and the spike goes up. All voltages are counted from rest.

**The start.** The file starts at rest and gives no shock. For a shock of 15 mV, set the voltage at the start to -15 in the file, or to +15 in the equations of the chapter, and leave the gates at their values at rest.

**In brackets.** The paper prints some values in brackets because they could not be measured well. They have `yes` in the last column of `gates.csv`. One value of m is above 1 (1.029) and one rate is below zero (-0.14); this is the scatter of the measurement.

No value was read from a graph.

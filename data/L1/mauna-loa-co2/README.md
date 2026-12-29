# Carbon dioxide in the air at Mauna Loa

Monthly and annual means of the carbon dioxide in the air at the Mauna Loa Observatory, Hawaii, from March 1958 to November 2026, in parts in a million (molecules of carbon dioxide in a million molecules of dry air).

- `extract/monthly.csv` has one row for each month: `year`, `month`, `ppm` (the monthly mean) and `ppm_without_season` (the same with the mean yearly wave taken off, as NOAA computed it).
- `extract/annual.csv` has the mean of the twelve months of each full year, 1959 to 2025, worked out from the first file. The annual file of NOAA gives the same numbers to within 0.01.

Things to know before you use it:

- The months from March 1958 to April 1974 were measured by C. David Keeling of the Scripps Institution of Oceanography. NOAA measured the later ones.
- The eruption of the volcano stopped the measurements on 29 November 2022. The months from December 2022 to the start of July 2023 come from a site on Maunakea, about 21 miles (34 km) to the north.
- A few missing months were filled in by NOAA from their neighbours. The original file marks them; this extract does not.
- NOAA may still correct the months of the last year.

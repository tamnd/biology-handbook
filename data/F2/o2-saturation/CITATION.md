# How to cite the data

Biology 3.0, data set `F2/o2-saturation`: the oxygen saturation of human haemoglobin at a set of oxygen partial pressures, computed on 2026-12-23 from the blood dissociation equation of Severinghaus. Cite the equation paper below. The key is the name of the file in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| severinghaus1979 | the dissociation equation $S = 100 / (23400/(P^3 + 150P) + 1)$, with $P$ in mmHg | all 18 |

The saturations were computed by this repository from the equation, not read from a table or a figure in the paper. The equation reproduces the measured oxygen-haemoglobin dissociation curve of normal human blood at body heat and pH 7.4. The partial pressure that half-fills the haemoglobin, P50, is near 26.8 mmHg.

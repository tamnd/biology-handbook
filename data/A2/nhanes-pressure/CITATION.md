# How to cite the data

Centers for Disease Control and Prevention, National Center for Health Statistics. National Health and Nutrition Examination Survey, August 2021 to August 2023: Blood Pressure, Oscillometric Measurements (BPXO_L); Body Measures (BMX_L); Demographic Variables and Sample Weights (DEMO_L). Hyattsville, Maryland, 2024. https://wwwn.cdc.gov/nchs/nhanes/

Biology 3.0, data set `A2/nhanes-pressure`, made on 2026-12-29 from the three files. The key is the name of the file in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| nhanes2023bpxo | blood pressure (BPXOSY1 to 3, BPXODI1 to 3), height (BMXHT), sex, age, the examination weight and the design of the sample | `people.csv`, all 7,518 rows; `by-age.csv`, all 18 rows |
| nhanesweights | what a sample weight means | none; it is the guide for the column `weight_thousands` |

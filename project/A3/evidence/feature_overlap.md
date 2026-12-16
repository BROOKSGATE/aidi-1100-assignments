# Feature overlap

Source: 2024/2025 Queens sales workbooks, PLUTO 24v2. Script: `project/A3/eda/feature_overlap.py`.
Rows: 3,723 development rows (2025-01-02 to 2025-06-30), without shared mega-lots. VIF uses the 3,703 rows with no missing values.

## Rank (Spearman) correlation

| | Floor area | Lot area | Number of floors | Building age at sale | Floor area per unit | Size vs comparison homes |
|---|---|---|---|---|---|---|
| Floor area | 1.00 | 0.13 | 0.42 | -0.14 | 0.33 | 0.90 |
| Lot area | 0.13 | 1.00 | -0.14 | -0.13 | 0.28 | 0.18 |
| Number of floors | 0.42 | -0.14 | 1.00 | 0.24 | 0.14 | 0.40 |
| Building age at sale | -0.14 | -0.13 | 0.24 | 1.00 | -0.09 | -0.17 |
| Floor area per unit | 0.33 | 0.28 | 0.14 | -0.09 | 1.00 | 0.34 |
| Size vs comparison homes | 0.90 | 0.18 | 0.40 | -0.17 | 0.34 | 1.00 |

## VIF in logistic regression (with a column per ZIP)

How much of a feature the other columns already explain. 1 = none; above 5-10 is usually a concern.

| Feature | All six | Without floor area |
|---|---|---|
| Floor area | 357.8 | left out |
| Lot area | 1.7 | 1.7 |
| Number of floors | 1.6 | 1.6 |
| Building age at sale | 1.3 | 1.3 |
| Floor area per unit | 1.6 | 1.6 |
| Size vs comparison homes | 303.4 | 2.0 |

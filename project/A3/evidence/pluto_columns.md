# PLUTO 24v2 columns used in A3.md

Checked 2026-12-15 against the header of `pluto_24v2.csv` (from `nyc_pluto_24v2_csv.zip`, 92 columns).

| Column | Used for | In PLUTO 24v2 |
|---|---|---|
| `borough` | join to sales (Queens = QN) | ✅ |
| `block` | join to sales (BBL) | ✅ |
| `lot` | join to sales (BBL) | ✅ |
| `address` | address lookup | ✅ |
| `zipcode` | feature 1; comparison ZIP | ✅ |
| `bldgclass` | feature 2 | ✅ |
| `bldgarea` | features 3, 7, 8 | ✅ |
| `lotarea` | feature 4 | ✅ |
| `numfloors` | feature 5 | ✅ |
| `yearbuilt` | feature 6 | ✅ |
| `unitsres` | feature 7; mega-lot rule | ✅ |
| `numbldgs` | mega-lot rule | ✅ |
| `lotfront` | left out (0.91 with lotarea) | ✅ |

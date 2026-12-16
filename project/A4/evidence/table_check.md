# Table check

Written by `project/A4/build_table.py`; don't edit by hand.

## Reference counts

| Check | Expected | Found | |
|---|---|---|---|
| 2025 eligible sales joined to PLUTO | 7,908 | 7,908 | ✅ |
| Labelled 2025 rows | 7,894 | 7,894 | ✅ |
| January–June rows · share of `1`s | 3,750 · 54.1% | 3,750 · 54.1% | ✅ |
| July–December rows · share of `1`s | 4,144 · 53.1% | 4,144 · 53.1% | ✅ |
| January–June rows without shared mega-lots | 3,723 | 3,723 | ✅ |

## One price recorded on several lots (January–June)

- 26 rows in 11 groups share a block, date and price with another lot; 80.8% of them are `1`, against 54.1% of all January–June rows
- Kept: the price may cover several homes, but removing them would change the reference counts

## Missing values in the rows the models train on

| Feature | Missing |
|---|---|
| `zipcode` | 0 |
| `bldgclass` | 0 |
| `bldgarea` | 17 |
| `lotarea` | 0 |
| `numfloors` | 20 |
| `age_at_sale` | 17 |
| `area_per_unit` | 17 |
| `size_vs_comparison` | 17 |

## File fingerprints (SHA-256)

| File | Fingerprint |
|---|---|
| `2024_queens.xlsx` | `2a4dd2e74b663a5326463a1caa60b69c8a88164600e2c62f2992121a61a128b4` |
| `2025_queens.xlsx` | `98fd6174560c1d4f8e8c2ac7cf39f5125cb6f90ffd678bf19c18f28c83fe1164` |
| `pluto_24v2.csv` | `0cdb26378a9f9ad4795e142703ea095e559c9c822105204e818a024fd2c91b95` |
| `training_table.csv` | `cb581fbe00c6dfb2c297f7e950b7437bf203c5e1a609a5f8f786a1189ca534a5` |

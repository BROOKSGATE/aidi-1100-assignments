# Sales counts

Source: `2024_queens.xlsx`, `2025_queens.xlsx`, PLUTO 24v2 (Queens lots). Script: `project/A3/eda/sales_counts.py`.

## 2024

| Filter | Sales |
|---|---|
| all sales | 25,003 |
| building class 01-03 | 14,778 |
| and price >= $10,000 | 7,651 |
| and matched to PLUTO lot | 7,651 |
| and valid PLUTO ZIP (eligible) | 7,651 |

## 2025

| Filter | Sales |
|---|---|
| all sales | 27,258 |
| building class 01-03 | 16,341 |
| and price >= $10,000 | 7,918 |
| and matched to PLUTO lot | 7,908 |
| and valid PLUTO ZIP (eligible) | 7,908 |
| exact duplicates (same lot, date, price) | 0 |
| eligible after dropping duplicates | 7,908 |

**Repeat sales in 2025 (after dropping duplicates)**

| | Count |
|---|---|
| lots sold once | 7,381 |
| lots sold 2+ times | 239 |
| sales on those repeat lots | 527 |
| share of 2025 eligible sales on repeat lots | 6.7% |

**Same lot, same date, different price (2025):** 14 sales on 7 lot-days, all on block 16350 (lots 300 and 400). Several homes sharing one tax lot; kept as separate sales.

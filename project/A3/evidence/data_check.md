# Data check

Source: 2024/2025 Queens sales workbooks, PLUTO 24v2. Script: `project/A3/eda/data_check.py`.
Label: price > median of eligible sales in the same PLUTO ZIP, 12 months up to the day before; skipped if < 20 comparison sales.

## Labels (2025 eligible sales)

| | Count |
|---|---|
| eligible 2025 sales | 7,908 |
| skipped (< 20 comparison sales) | 14 (0.2%) |
| training rows (labelled) | 7,894 |
| ZIPs with labelled sales | 59 |
| median comparison sales per row | 154 |

## Share of 1s per split

| Split | Rows | Share of 1s |
|---|---|---|
| development (Jan-Jun) | 3,750 | 54.1% |
| holdout (Jul-Dec) | 4,144 | 53.1% |

| Month | Rows | Share of 1s |
|---|---|---|
| 2025-01 | 641 | 53.0% |
| 2025-02 | 592 | 51.0% |
| 2025-03 | 587 | 55.5% |
| 2025-04 | 629 | 55.2% |
| 2025-05 | 662 | 55.0% |
| 2025-06 | 639 | 54.9% |
| 2025-07 | 705 | 55.0% |
| 2025-08 | 626 | 54.0% |
| 2025-09 | 683 | 53.3% |
| 2025-10 | 746 | 52.3% |
| 2025-11 | 615 | 50.2% |
| 2025-12 | 769 | 53.4% |

## PLUTO 24v2 columns on training rows

| Column | Missing | Zero | Min | Median | Max | Skew |
|---|---|---|---|---|---|---|
| `lotarea` | 0 | 0 | 305 | 2860 | 1.22534e+07 | 14.6 |
| `bldgarea` | 0 | 33 | 0 | 1600 | 1.6e+06 | 14.5 |
| `resarea` | 55 | 2 | 0 | 1501 | 1.6e+06 | 14.4 |
| `unitsres` | 0 | 34 | 0 | 1 | 1887 | 14.5 |
| `unitstotal` | 0 | 33 | 0 | 1 | 1906 | 14.5 |
| `numfloors` | 40 | 0 | 1 | 2 | 4 | -0.2 |
| `numbldgs` | 0 | 43 | 0 | 1 | 1861 | 14.5 |
| `yearbuilt` | 0 | 35 | 0 | 1935 | 2023 | -14.2 |
| `builtfar` | 0 | 33 | 0 | 0.56 | 7.86 | 2.7 |
| `lotfront` | 0 | 5 | 0 | 29.5 | 6348 | 16.1 |
| `lotdepth` | 0 | 6 | 0 | 100 | 2530.83 | 18.5 |

`bldgclass`: 23 values; top: A1 2158, A5 1143, B3 872, A2 851, B2 847, B1 671
`zipcode`: 59 values

## Prices (development training rows)

- sale price: min $10,000, median $888,000, 99th pct $2,632,750, max $8,500,000
- sales under $100,000: 21; over $3M: 24

## Strong correlations (|r| ≥ 0.7, development rows)

- `lotarea` – `bldgarea`: 1.00
- `lotarea` – `resarea`: 1.00
- `lotarea` – `unitsres`: 1.00
- `lotarea` – `unitstotal`: 1.00
- `lotarea` – `lotfront`: 0.88
- `bldgarea` – `resarea`: 1.00
- `bldgarea` – `unitsres`: 1.00
- `bldgarea` – `unitstotal`: 1.00
- `bldgarea` – `lotfront`: 0.88
- `resarea` – `unitsres`: 1.00
- `resarea` – `unitstotal`: 1.00
- `resarea` – `lotfront`: 1.00
- `unitsres` – `unitstotal`: 1.00
- `unitsres` – `lotfront`: 0.88
- `unitstotal` – `lotfront`: 0.88

## Development vs holdout: PSI

PSI < 0.1 little change; 0.1–0.25 some; > 0.25 large.

| Feature | PSI |
|---|---|
| `price` | 0.011 |
| `comp_median` | 0.269 |
| `bldgarea` | 0.006 |
| `lotarea` | 0.004 |
| `yearbuilt` | 0.007 |
| `unitsres` | 0.001 |

## Follow-up: what drives the 1.00 correlations

- 27 development rows sit on 3 huge shared lots (block 16350 lots 300 and 400, block 16340 lot 50: 411–1,887 units, up to 12.3M sq ft). PLUTO there describes a whole community, not the house sold.
- Without those rows, rank (Spearman) correlations are moderate: `lotarea`–`lotfront` 0.91, `builtfar`–`lotarea` -0.70, `bldgarea`–`unitsres` 0.56; the rest below 0.6.
- `yearbuilt` = 0: 17 development rows (35 in all); `bldgarea` = 0: 17 development rows (33 in all).

## Sales column recorded after the sale

- The 2025 workbook's "present" columns reflect the tax system as of 05/04/2026 (workbook header), after every 2025 sale.
- `BUILDING CLASS AT PRESENT` differs from `BUILDING CLASS AT TIME OF SALE` on 48 eligible 2025 sales (0.6%): mostly one-family → two-family (A1/A2 → B3, 30 sales) and one-family → vacant land (A1 → V0, 3 sales).

"""A3 data check: labels, class share, PLUTO columns, odd values, split difference.

Run from the repo root:  .venv/bin/python project/A3/eda/data_check.py
Exploration only (no model code). Output: project/A3/evidence/data_check.md.
Holdout (Jul-Dec 2025) is used only to report class share and how it differs.
"""
from pathlib import Path

import numpy as np
import pandas as pd

from sales_counts import RAW, eligible, load_sales

OUT = Path("project/A3/evidence/data_check.md")
FEATS = ["lotarea", "bldgarea", "resarea", "unitsres", "unitstotal", "numfloors",
         "numbldgs", "yearbuilt", "builtfar", "lotfront", "lotdepth", "bldgclass", "zipcode"]


def load_pluto() -> pd.DataFrame:
    p = pd.read_csv(RAW / "pluto/pluto_24v2.csv", usecols=["borough", "block", "lot", "address"] + FEATS,
                    low_memory=False)
    return p[p["borough"] == "QN"].drop_duplicates(["block", "lot"])


def label(sales: pd.DataFrame) -> pd.DataFrame:
    """Comparison median from eligible sales in the same ZIP, 12 months up to the day before."""
    sales = sales.assign(date=pd.to_datetime(sales["date"]), price=pd.to_numeric(sales["price"]))
    out = []
    for z, g in sales.groupby("zipcode"):
        g = g.sort_values("date")
        d, p = g["date"].to_numpy(), g["price"].to_numpy()
        for _, row in g[g["date"].dt.year == 2025].iterrows():
            start = np.datetime64(row["date"] - pd.DateOffset(months=12))
            m = (d >= start) & (d < np.datetime64(row["date"]))
            n = int(m.sum())
            med = float(np.median(p[m])) if n else np.nan
            out.append({**row.to_dict(), "n_comp": n, "comp_median": med})
    df = pd.DataFrame(out)
    df["skipped"] = df["n_comp"] < 20
    df["label"] = np.where(df["skipped"], np.nan, (df["price"] > df["comp_median"]).astype(float))
    df["split"] = np.where(df["date"].dt.month <= 6, "development (Jan-Jun)", "holdout (Jul-Dec)")
    return df


def psi(a: pd.Series, b: pd.Series, bins: int = 10) -> float:
    a, b = a.dropna(), b.dropna()
    edges = np.unique(np.quantile(a, np.linspace(0, 1, bins + 1)))
    edges[0], edges[-1] = -np.inf, np.inf
    pa = np.histogram(a, edges)[0] / len(a) + 1e-6
    pb = np.histogram(b, edges)[0] / len(b) + 1e-6
    return float(np.sum((pa - pb) * np.log(pa / pb)))


def main() -> None:
    pluto = load_pluto()
    s24, _ = eligible(load_sales(RAW / "2024_queens.xlsx"), pluto[["block", "lot", "zipcode", "address", "borough"]])
    s25, _ = eligible(load_sales(RAW / "2025_queens.xlsx"), pluto[["block", "lot", "zipcode", "address", "borough"]])
    both = pd.concat([s24, s25])[["block", "lot", "zipcode", "date", "price", "bcc"]]
    df = label(both)
    df = df.merge(pluto.drop(columns=["zipcode", "address", "borough"]), on=["block", "lot"], how="left")
    rows = df[~df["skipped"]]
    L = ["# Data check", "",
         "Source: 2024/2025 Queens sales workbooks, PLUTO 24v2. Script: `project/A3/eda/data_check.py`.",
         "Label: price > median of eligible sales in the same PLUTO ZIP, 12 months up to the day before; "
         "skipped if < 20 comparison sales.", ""]

    L += ["## Labels (2025 eligible sales)", "", "| | Count |", "|---|---|",
          f"| eligible 2025 sales | {len(df):,} |",
          f"| skipped (< 20 comparison sales) | {int(df['skipped'].sum()):,} ({df['skipped'].mean():.1%}) |",
          f"| training rows (labelled) | {len(rows):,} |",
          f"| ZIPs with labelled sales | {rows['zipcode'].nunique()} |",
          f"| median comparison sales per row | {int(rows['n_comp'].median())} |", ""]

    L += ["## Share of 1s per split", "", "| Split | Rows | Share of 1s |", "|---|---|---|"]
    for k, g in rows.groupby("split"):
        L.append(f"| {k} | {len(g):,} | {g['label'].mean():.1%} |")
    L += ["", "| Month | Rows | Share of 1s |", "|---|---|---|"]
    for k, g in rows.groupby(rows["date"].dt.month):
        L.append(f"| 2025-{k:02d} | {len(g):,} | {g['label'].mean():.1%} |")

    # Development rows only: this table guides preprocessing, so the holdout stays out of it.
    dev = rows[rows["split"].str.startswith("dev")]
    num = [c for c in FEATS if c not in ("bldgclass", "zipcode")]
    L += ["", "## PLUTO 24v2 columns on development rows", "",
          "| Column | Missing | Zero | Min | Median | Max | Skew |", "|---|---|---|---|---|---|---|"]
    for c in num:
        x = dev[c]
        L.append(f"| `{c}` | {x.isna().sum()} | {(x == 0).sum()} | {x.min():g} | {x.median():g} | {x.max():g} | {x.skew():.1f} |")
    L += ["", f"`bldgclass`: {dev['bldgclass'].nunique()} values; top: "
          + ", ".join(f"{k} {v}" for k, v in dev["bldgclass"].value_counts().head(6).items()),
          f"`zipcode`: {dev['zipcode'].nunique()} values", ""]

    fit = dev[~((dev["unitsres"] > 3) | (dev["numbldgs"] > 3))]
    L += ["## Rows the models train on (development, without shared mega-lots)", "",
          f"- rows: {len(fit):,} ({len(dev) - len(fit)} on shared mega-lots dropped)",
          f"- ZIPs: {fit['zipcode'].nunique()}; building classes: {fit['bldgclass'].nunique()}",
          f"- skew: `lotarea` {fit['lotarea'].skew():.1f}, `bldgarea` {fit['bldgarea'].skew():.1f}",
          f"- zeros: `yearbuilt` {(fit['yearbuilt'] == 0).sum()}, `bldgarea` {(fit['bldgarea'] == 0).sum()}, "
          f"`unitsres` {(fit['unitsres'] == 0).sum()}; blank `numfloors`: {fit['numfloors'].isna().sum()}", ""]

    L += ["## Prices (development training rows)", "",
          f"- sale price: min ${dev['price'].min():,.0f}, median ${dev['price'].median():,.0f}, "
          f"99th pct ${dev['price'].quantile(.99):,.0f}, max ${dev['price'].max():,.0f}",
          f"- sales under $100,000: {(dev['price'] < 100_000).sum()}; over $3M: {(dev['price'] > 3_000_000).sum()}", ""]

    corr = dev[["lotarea", "bldgarea", "resarea", "unitsres", "unitstotal", "numfloors", "builtfar", "lotfront"]].corr()
    pairs = [(a, b, corr.loc[a, b]) for i, a in enumerate(corr) for b in corr.columns[i + 1:] if abs(corr.loc[a, b]) >= 0.7]
    L += ["## Strong correlations (|r| ≥ 0.7, development rows)", ""]
    L += [f"- `{a}` – `{b}`: {r:.2f}" for a, b, r in pairs] or ["- none"]

    hold = rows[rows["split"].str.startswith("hold")]
    L += ["", "## Development vs holdout: PSI", "",
          "PSI < 0.1 little change; 0.1–0.25 some; > 0.25 large.", "", "| Feature | PSI |", "|---|---|"]
    for c in ["price", "comp_median", "bldgarea", "lotarea", "yearbuilt", "unitsres"]:
        L.append(f"| `{c}` | {psi(dev[c], hold[c]):.3f} |")
    OUT.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()

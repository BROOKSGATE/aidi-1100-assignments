"""A3 overlap check: do any of the chosen number features say nearly the same thing?

Run from the repo root:  .venv/bin/python project/A3/eda/feature_overlap.py
Exploration only (no model code). Output: project/A3/evidence/feature_overlap.md.
Sales from July 2025 on are dropped before anything is calculated (holdout).
"""
from pathlib import Path

import numpy as np
import pandas as pd

from data_check import label, load_pluto
from sales_counts import RAW, eligible, load_sales

OUT = Path("project/A3/evidence/feature_overlap.md")
HOLDOUT_START = "2025-07-01"
NAMES = {"floor_area": "Floor area", "lot_area": "Lot area", "floors": "Number of floors",
         "age": "Building age at sale", "area_per_unit": "Floor area per unit",
         "size_ratio": "Size vs comparison homes"}


def development_rows() -> pd.DataFrame:
    """Labelled January-June sales without shared mega-lots, with the six number features."""
    pluto = load_pluto()
    keys = pluto[["block", "lot", "zipcode", "address", "borough"]]
    sales = pd.concat([eligible(load_sales(RAW / f"{y}_queens.xlsx"), keys)[0] for y in (2024, 2025)])
    sales = sales[["block", "lot", "zipcode", "date", "price", "bcc"]]
    sales["date"] = pd.to_datetime(sales["date"])
    sales = sales[sales["date"] < HOLDOUT_START]
    facts = pluto.drop(columns=["zipcode", "address", "borough"])

    comps = sales.merge(facts, on=["block", "lot"], how="left")
    comps = comps[~((comps["unitsres"] > 3) | (comps["numbldgs"] > 3)) & (comps["bldgarea"] > 0)]

    d = label(sales)
    d = d[~d["skipped"]].merge(facts, on=["block", "lot"], how="left")
    d = d[~((d["unitsres"] > 3) | (d["numbldgs"] > 3))].copy()
    typical = [comps.loc[(comps["zipcode"] == z) & (comps["date"] < t)
                         & (comps["date"] >= t - pd.DateOffset(months=12)), "bldgarea"].median()
               for z, t in zip(d["zipcode"], d["date"])]
    d["floor_area"] = d["bldgarea"].where(d["bldgarea"] > 0)
    d["lot_area"] = d["lotarea"]
    d["floors"] = d["numfloors"]
    d["age"] = (d["date"].dt.year - d["yearbuilt"]).where(d["yearbuilt"] > 0)
    d["area_per_unit"] = d["floor_area"] / d["unitsres"].where(d["unitsres"] > 0)
    d["size_ratio"] = d["floor_area"] / typical
    return d


def vif(x: pd.DataFrame, zips: pd.DataFrame) -> dict[str, float]:
    """VIF = 1 / (1 - R2) when each feature is predicted from the others plus the ZIP columns."""
    out = {}
    for c in x:
        a = np.column_stack([np.ones(len(x)), x.drop(columns=c), zips])
        left = x[c] - a @ np.linalg.lstsq(a, x[c], rcond=None)[0]
        out[c] = float(x[c].var(ddof=0) / left.var(ddof=0))
    return out


def main() -> None:
    d = development_rows()
    corr = d[list(NAMES)].corr("spearman")

    # As logistic regression would see them: sizes logged, one column per ZIP.
    x = d[list(NAMES)].dropna().copy()
    sizes = ["floor_area", "lot_area", "area_per_unit", "size_ratio"]
    x[sizes] = np.log(x[sizes])
    zips = pd.get_dummies(d.loc[x.index, "zipcode"], drop_first=True).astype(float)
    both, kept = vif(x, zips), vif(x.drop(columns="floor_area"), zips)

    L = ["# Feature overlap", "",
         "Source: 2024/2025 Queens sales workbooks, PLUTO 24v2. Script: `project/A3/eda/feature_overlap.py`.",
         f"Rows: {len(d):,} development rows ({d['date'].min():%Y-%m-%d} to {d['date'].max():%Y-%m-%d}), "
         f"without shared mega-lots. VIF uses the {len(x):,} rows with no missing values.", "",
         "## Rank (Spearman) correlation", "",
         "| | " + " | ".join(NAMES.values()) + " |", "|---" * (len(NAMES) + 1) + "|"]
    L += [f"| {NAMES[r]} | " + " | ".join(f"{corr.loc[r, c]:.2f}" for c in NAMES) + " |" for r in NAMES]
    L += ["", "## VIF in logistic regression (with a column per ZIP)", "",
          "How much of a feature the other columns already explain. 1 = none; above 5-10 is usually a concern.", "",
          "| Feature | All six | Without floor area |", "|---|---|---|"]
    L += [f"| {NAMES[c]} | {both[c]:.1f} | {f'{kept[c]:.1f}' if c in kept else 'left out'} |" for c in NAMES]
    OUT.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()

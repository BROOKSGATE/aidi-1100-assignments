"""A3 data check: eligible sales and repeat / duplicate sales of a lot.

Run from the repo root:  .venv/bin/python project/A3/eda/sales_counts.py
Exploration only (no model code). Output goes to project/A3/evidence/.
"""
from pathlib import Path

import pandas as pd

RAW = Path("project/data/raw")
OUT = Path("project/A3/evidence/sales_counts.md")


def load_sales(path: Path) -> pd.DataFrame:
    df = pd.read_excel(path, header=6)
    df.columns = [" ".join(str(c).split()).upper() for c in df.columns]
    df = df.dropna(how="all")
    return df.rename(columns={"SALE PRICE": "price", "SALE DATE": "date",
                              "BLOCK": "block", "LOT": "lot",
                              "BUILDING CLASS CATEGORY": "bcc"})


def load_pluto_queens() -> pd.DataFrame:
    cols = ["borough", "block", "lot", "zipcode", "address"]
    p = pd.read_csv(RAW / "pluto/pluto_24v2.csv", usecols=cols, low_memory=False)
    p = p[p["borough"] == "QN"]
    return p.drop_duplicates(["block", "lot"])


def eligible(sales: pd.DataFrame, pluto: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    n = {"all sales": len(sales)}
    s = sales[sales["bcc"].astype(str).str[:2].isin(["01", "02", "03"])]
    n["building class 01-03"] = len(s)
    s = s[pd.to_numeric(s["price"], errors="coerce") >= 10_000]
    n["and price >= $10,000"] = len(s)
    s = s.merge(pluto, on=["block", "lot"], how="inner")
    n["and matched to PLUTO lot"] = len(s)
    s = s[s["zipcode"].notna() & (s["zipcode"] > 0)]
    n["and valid PLUTO ZIP (eligible)"] = len(s)
    return s, n


def main() -> None:
    pluto = load_pluto_queens()
    lines = ["# Sales counts", "",
             "Source: `2024_queens.xlsx`, `2025_queens.xlsx`, PLUTO 24v2 (Queens lots). "
             "Script: `project/A3/eda/sales_counts.py`.", ""]
    for year in (2024, 2025):
        s, n = eligible(load_sales(RAW / f"{year}_queens.xlsx"), pluto)
        lines += [f"## {year}", "", "| Filter | Sales |", "|---|---|"]
        lines += [f"| {k} | {v:,} |" for k, v in n.items()]
        if year == 2025:
            key = ["block", "lot", "date", "price"]
            dupes = s.duplicated(key).sum()
            d = s.drop_duplicates(key)
            per_lot = d.groupby(["block", "lot"]).size()
            lines += [
                f"| exact duplicates (same lot, date, price) | {dupes:,} |",
                f"| eligible after dropping duplicates | {len(d):,} |",
                "", "**Repeat sales in 2025 (after dropping duplicates)**", "",
                "| | Count |", "|---|---|",
                f"| lots sold once | {(per_lot == 1).sum():,} |",
                f"| lots sold 2+ times | {(per_lot >= 2).sum():,} |",
                f"| sales on those repeat lots | {per_lot[per_lot >= 2].sum():,} |",
                f"| share of 2025 eligible sales on repeat lots | {per_lot[per_lot >= 2].sum() / len(d):.1%} |",
            ]
        lines.append("")
    OUT.write_text("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()

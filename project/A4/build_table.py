"""Build the labelled training table from the raw NYC files, then check its counts.

Run from the repo root:  .venv/bin/python project/A4/build_table.py

raw files -> eligible sales -> PLUTO join -> labels -> features
Table: project/data/processed/training_table.csv (not in git; this command rebuilds it)
Check: project/A4/evidence/table_check.md
"""
import hashlib
import sys
from pathlib import Path

import pandas as pd

from features import FEATURES, build_features, on_mega_lot
from labels import label_sale

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "project/data/raw"
RAW_FILES = [RAW / "2024_queens.xlsx", RAW / "2025_queens.xlsx", RAW / "pluto/pluto_24v2.csv"]
TABLE = ROOT / "project/data/processed/training_table.csv"
CHECK = ROOT / "project/A4/evidence/table_check.md"
HOLDOUT_START = "2025-07-01"
PLUTO_COLUMNS = ["borough", "block", "lot", "zipcode", "bldgclass", "bldgarea", "lotarea",
                 "numfloors", "yearbuilt", "unitsres", "numbldgs"]

# The brief's reference counts, plus the training rows from A3 (A4.md, acceptance checks).
EXPECTED = {
    "2025 eligible sales joined to PLUTO": "7,908",
    "Labelled 2025 rows": "7,894",
    "January–June rows · share of `1`s": "3,750 · 54.1%",
    "July–December rows · share of `1`s": "4,144 · 53.1%",
    "January–June rows without shared mega-lots": "3,723",
}


def read_sales(path: Path) -> pd.DataFrame:
    raw = pd.read_excel(path, header=6).dropna(how="all")
    raw.columns = [" ".join(str(c).split()).upper() for c in raw.columns]
    return pd.DataFrame({"block": raw["BLOCK"], "lot": raw["LOT"],
                         "category": raw["BUILDING CLASS CATEGORY"].astype(str).str[:2],
                         "date": pd.to_datetime(raw["SALE DATE"]),
                         "price": pd.to_numeric(raw["SALE PRICE"], errors="coerce")})


def eligible_sales() -> pd.DataFrame:
    """One- to three-family homes sold for $10,000 or more, on a PLUTO lot with a valid ZIP."""
    sales = pd.concat([read_sales(p) for p in RAW_FILES[:2]])
    sales = sales[sales["category"].isin(["01", "02", "03"]) & (sales["price"] >= 10_000)]
    pluto = pd.read_csv(RAW_FILES[2], usecols=PLUTO_COLUMNS, low_memory=False)
    pluto = pluto[pluto["borough"] == "QN"].drop_duplicates(["block", "lot"])
    sales = sales.merge(pluto, on=["block", "lot"], how="inner")
    sales = sales[sales["zipcode"] > 0]
    return sales.sort_values(["date", "block", "lot", "price"]).reset_index(drop=True)


def build(sales: pd.DataFrame) -> pd.DataFrame:
    """One row per labelled 2025 sale: who, when, label, then the 8 features."""
    by_zip = dict(list(sales.groupby("zipcode")))  # same answer, less searching
    rows = []
    for sale in sales[sales["date"].dt.year == 2025].to_dict("records"):
        past = by_zip[sale["zipcode"]]
        label = label_sale(sale["price"], sale["zipcode"], sale["date"], past)
        if label["label"] is None:
            continue
        rows.append({"block": sale["block"], "lot": sale["lot"], "sale_date": sale["date"],
                     "price": sale["price"], **label, "on_mega_lot": bool(on_mega_lot(sale)),
                     **build_features(sale, sale["date"], past)})
    return pd.DataFrame(rows)


def load_rows(open_holdout: bool = False) -> pd.DataFrame:
    """Rows the models may use: January–June, without shared mega-lots.

    open_holdout=True returns July–December instead. Only the final scoring run uses it.
    """
    table = pd.read_csv(TABLE, dtype={"zipcode": str, "bldgclass": str}, parse_dates=["sale_date"])
    table = table[~table["on_mega_lot"]]
    in_holdout = table["sale_date"] >= HOLDOUT_START
    return table[in_holdout if open_holdout else ~in_holdout].reset_index(drop=True)


def counts(sales: pd.DataFrame, table: pd.DataFrame) -> dict:
    dev = table[table["sale_date"] < HOLDOUT_START]
    hold = table[table["sale_date"] >= HOLDOUT_START]

    def share(rows):
        return f"{len(rows):,} · {rows['label'].mean():.1%}"

    return dict(zip(EXPECTED, [f"{(sales['date'].dt.year == 2025).sum():,}", f"{len(table):,}",
                               share(dev), share(hold), f"{(~dev['on_mega_lot']).sum():,}"]))


def fingerprint(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_check(found: dict, table: pd.DataFrame) -> None:
    dev = table[table["sale_date"] < HOLDOUT_START]
    shared = dev[dev.duplicated(["block", "sale_date", "price"], keep=False)]
    groups = shared.groupby(["block", "sale_date", "price"]).ngroups
    missing = dev.loc[~dev["on_mega_lot"], FEATURES].isna().sum()
    lines = ["# Table check", "", "Written by `project/A4/build_table.py`; don't edit by hand.", "",
             "## Reference counts", "", "| Check | Expected | Found | |", "|---|---|---|---|"]
    lines += [f"| {k} | {v} | {found[k]} | {'✅' if found[k] == v else '❌'} |" for k, v in EXPECTED.items()]
    lines += ["", "## One price recorded on several lots (January–June)", "",
              f"- {len(shared)} rows in {groups} groups share a block, date and price with another lot; "
              f"{shared['label'].mean():.1%} of them are `1`, against {dev['label'].mean():.1%} of all January–June rows",
              "- Kept: the price may cover several homes, but removing them would change the reference counts", "",
              "## Missing values in the rows the models train on", "", "| Feature | Missing |", "|---|---|"]
    lines += [f"| `{k}` | {v} |" for k, v in missing.items()]
    lines += ["", "## File fingerprints (SHA-256)", "", "| File | Fingerprint |", "|---|---|"]
    lines += [f"| `{p.name}` | `{fingerprint(p)}` |" for p in [*RAW_FILES, TABLE]]
    CHECK.parent.mkdir(parents=True, exist_ok=True)
    CHECK.write_text("\n".join(lines) + "\n")


def main() -> None:
    sales = eligible_sales()
    table = build(sales)
    TABLE.parent.mkdir(parents=True, exist_ok=True)
    table.to_csv(TABLE, index=False)
    found = counts(sales, table)
    write_check(found, table)
    for name, expected in EXPECTED.items():
        print(f"{'OK ' if found[name] == expected else 'BAD'} {name}: {found[name]} (expected {expected})")
    print(f"Table: {TABLE.relative_to(ROOT)}")
    if found != EXPECTED:
        sys.exit("Counts don't match the brief. Find out why before using this table.")


if __name__ == "__main__":
    main()

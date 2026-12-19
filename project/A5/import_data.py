"""Part 2 import: raw PLUTO and sales files -> checked, feature-ready SQLite.

Run from the repo root:
    .venv/bin/python project/A5/import_data.py
    .venv/bin/python project/A5/import_data.py --extra-lots project/A5/data/bad_lots.csv \
                                               --extra-sales project/A5/data/bad_sales.csv

Every record is checked against the data contract first. Failures go to the
rejects file with a reason and never reach the clean data. Rerunning replaces
rows by their key, so it never adds duplicates.
"""
import argparse
import re
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "project/data/raw"
PROCESSED = ROOT / "project/data/processed"
PLUTO_FILE = RAW / "pluto/pluto_24v2.csv"
SALES_FILES = [RAW / "2024_queens.xlsx", RAW / "2025_queens.xlsx"]
DB = PROCESSED / "a5.sqlite"
REJECTS = PROCESSED / "a5_rejects.csv"
PLUTO_VERSION = "24v2"

# Schema: column -> SQLite type. The first line of each table is its key.
LOTS = {"bbl": "TEXT PRIMARY KEY", "block": "INTEGER", "lot": "INTEGER", "address": "TEXT",
        "address_key": "TEXT", "zipcode": "TEXT", "bldgclass": "TEXT", "bldgarea": "REAL",
        "lotarea": "REAL", "numfloors": "REAL", "yearbuilt": "REAL", "unitsres": "REAL",
        "numbldgs": "REAL"}
SALES = {"bbl": "TEXT", "date": "TEXT", "price": "REAL", "category": "TEXT"}
SALES_KEY = "PRIMARY KEY (bbl, date, price)"
NOT_NEGATIVE = ["bldgarea", "lotarea", "numfloors", "unitsres", "numbldgs"]
HOME_CATEGORIES = {"01", "02", "03"}  # one-, two- and three-family homes, as in A4
MIN_PRICE = 10_000                    # below this, A4 treats a sale as not at market value

STREET_WORDS = {"ST": "STREET", "AVE": "AVENUE", "AV": "AVENUE", "BLVD": "BOULEVARD", "RD": "ROAD",
                "PL": "PLACE", "DR": "DRIVE", "LN": "LANE", "CT": "COURT", "TPKE": "TURNPIKE",
                "PKWY": "PARKWAY", "TER": "TERRACE", "CRES": "CRESCENT", "HWY": "HIGHWAY"}


def address_key(address) -> str:
    """The A3 cleaning: upper case, no punctuation, '126TH' -> '126', 'ST' -> 'STREET'."""
    text = re.sub(r"[^A-Z0-9 -]", " ", str(address).upper())
    text = re.sub(r"\b(\d+)(ST|ND|RD|TH)\b", r"\1", text)
    return " ".join(STREET_WORDS.get(word, word) for word in text.split())


def make_bbl(block, lot) -> str:
    """Queens borough 4 + 5-digit block + 4-digit lot, e.g. 4123890080."""
    return f"4{int(block):05d}{int(lot):04d}"


def _whole(values) -> pd.Series:
    """Numbers that are whole, else missing."""
    numbers = pd.to_numeric(values, errors="coerce")
    return numbers.where(numbers == numbers.round())


def _split(frame, problems):
    """Rows with no problem are clean; the rest go to rejects with every reason joined."""
    reasons = pd.Series("", index=frame.index)
    for reason, bad in problems.items():
        reasons = reasons.where(~bad, reasons + "; " + reason)
    bad = reasons != ""
    rejects = frame[bad].copy()
    rejects["reason"] = reasons[bad].str.lstrip("; ")
    return frame[~bad].copy(), rejects


def check_lots(raw: pd.DataFrame):
    """PLUTO rows -> (clean Queens lots, rejects with a reason). Other boroughs are left out."""
    raw = raw[raw["borough"] == "QN"].reset_index(drop=True)
    block, lot = _whole(raw["block"]), _whole(raw["lot"])
    zipcode = _whole(raw["zipcode"])
    year = pd.to_numeric(raw["yearbuilt"], errors="coerce")
    problems = {
        "BBL: block must be 1-99999 and lot 1-9999": ~(block.between(1, 99_999) & lot.between(1, 9_999)),
        "ZIP must be 5 digits": ~zipcode.between(10_000, 99_999),
        "yearbuilt must be 0 (unknown) or 1600-2025": year.notna() & (year != 0) & ~year.between(1600, 2025),
    }
    for column in NOT_NEGATIVE:
        problems[f"{column} must not be negative or text"] = (
            raw[column].notna() & ~(pd.to_numeric(raw[column], errors="coerce") >= 0))
    clean, rejects = _split(raw, problems)
    clean["bbl"] = [make_bbl(b, l) for b, l in zip(clean["block"], clean["lot"])]
    clean["zipcode"] = clean["zipcode"].astype(float).astype(int).astype(str)
    clean["address_key"] = clean["address"].map(lambda a: address_key(a) if pd.notna(a) else None)
    clean = clean.drop_duplicates("bbl")
    for column in ["block", "lot"]:
        clean[column] = clean[column].astype(float).astype(int)
    for column in NOT_NEGATIVE + ["yearbuilt"]:
        clean[column] = pd.to_numeric(clean[column])
    return clean[list(LOTS)], rejects


def check_sales(raw: pd.DataFrame):
    """Sale rows -> (clean eligible home sales, rejects). Valid but ineligible sales are skipped."""
    raw = raw.reset_index(drop=True)
    block, lot = _whole(raw["block"]), _whole(raw["lot"])
    date = pd.to_datetime(raw["date"], errors="coerce", format="mixed")
    price = pd.to_numeric(raw["price"], errors="coerce")
    problems = {
        "BBL: block must be 1-99999 and lot 1-9999": ~(block.between(1, 99_999) & lot.between(1, 9_999)),
        "date must be a real date": date.isna(),
        "price must be a number, 0 or more": ~(price >= 0),
    }
    clean, rejects = _split(raw, problems)
    clean["date"] = date[clean.index].dt.strftime("%Y-%m-%d")
    clean["price"] = price[clean.index]
    clean["category"] = clean["category"].astype(str).str[:2]
    clean = clean[clean["category"].isin(HOME_CATEGORIES) & (clean["price"] >= MIN_PRICE)]
    clean["bbl"] = [make_bbl(b, l) for b, l in zip(clean["block"], clean["lot"])]
    return clean[list(SALES)], rejects


def load(db: Path, lots: pd.DataFrame, sales: pd.DataFrame) -> None:
    """Write clean rows into SQLite. A rerun replaces rows with the same key: no duplicates."""
    with sqlite3.connect(db) as con:
        lot_columns = ", ".join(f"{c} {t}" for c, t in LOTS.items())
        sale_columns = ", ".join(f"{c} {t}" for c, t in SALES.items())
        con.execute(f"CREATE TABLE IF NOT EXISTS lots ({lot_columns})")
        con.execute(f"CREATE TABLE IF NOT EXISTS sales ({sale_columns}, {SALES_KEY})")
        con.execute("CREATE INDEX IF NOT EXISTS lots_by_address ON lots (address_key, zipcode)")
        # Past sales for features.py: eligible sales joined to their clean lot.
        con.execute("""CREATE VIEW IF NOT EXISTS past_sales AS
            SELECT s.bbl, s.date, s.price, l.zipcode, l.bldgarea, l.unitsres, l.numbldgs
            FROM sales s JOIN lots l ON l.bbl = s.bbl""")
        for table, frame in [("lots", lots), ("sales", sales)]:
            marks = ", ".join("?" * len(frame.columns))
            rows = frame.astype(object).where(frame.notna(), None).itertuples(index=False)
            con.executemany(f"INSERT OR REPLACE INTO {table} VALUES ({marks})", rows)


def read_pluto(path: Path) -> pd.DataFrame:
    return pd.read_csv(path, usecols=["borough", "block", "lot", "address", *list(LOTS)[5:]],
                       dtype=str, low_memory=False)


def read_sales(path: Path) -> pd.DataFrame:
    """NYC rolling-sales sheet (header on row 7) -> block, lot, category, date, price."""
    raw = pd.read_excel(path, header=6, dtype=str).dropna(how="all")
    raw.columns = [" ".join(str(c).split()).upper() for c in raw.columns]
    return pd.DataFrame({"block": raw["BLOCK"], "lot": raw["LOT"],
                         "category": raw["BUILDING CLASS CATEGORY"],
                         "date": raw["SALE DATE"], "price": raw["SALE PRICE"]})


def run(extra_lots=None, extra_sales=None, db=DB, rejects_file=REJECTS) -> dict:
    """The whole import. Extra files (same columns) are fed in after the real data."""
    raw_lots = pd.concat([read_pluto(PLUTO_FILE)] + ([pd.read_csv(extra_lots, dtype=str)] if extra_lots else []))
    raw_sales = pd.concat([read_sales(p).assign(source=p.name) for p in SALES_FILES]
                          + ([pd.read_csv(extra_sales, dtype=str).assign(source=Path(extra_sales).name)]
                             if extra_sales else []))
    lots, lot_rejects = check_lots(raw_lots)
    sales, sale_rejects = check_sales(raw_sales)
    db.parent.mkdir(parents=True, exist_ok=True)
    load(db, lots, sales)
    rejects = pd.concat([lot_rejects.assign(table="lots"), sale_rejects.assign(table="sales")])
    rejects[["table", "reason"] + [c for c in rejects.columns if c not in ("table", "reason")]].to_csv(
        rejects_file, index=False)  # rewritten each run, so it never grows
    with sqlite3.connect(db) as con:
        counted = {t: con.execute(f"select count(*) from {t}").fetchone()[0]
                   for t in ["lots", "sales", "past_sales"]}
        counted["2025 past_sales"] = con.execute(
            "select count(*) from past_sales where date like '2025-%'").fetchone()[0]
    return {**counted, "rejected lots": len(lot_rejects), "rejected sales": len(sale_rejects)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--extra-lots", help="CSV of extra PLUTO rows, e.g. bad records")
    parser.add_argument("--extra-sales", help="CSV of extra sale rows, e.g. bad records")
    args = parser.parse_args()
    for name, value in run(args.extra_lots, args.extra_sales).items():
        print(f"{name:>16}: {value:,}")
    print(f"clean data: {DB.relative_to(ROOT)}\n   rejects: {REJECTS.relative_to(ROOT)}")

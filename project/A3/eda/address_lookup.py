"""A3 check: can an address find its PLUTO lot? (Part 4: features from an address.)

Run from the repo root:  PYTHONPATH=project/A3/eda .venv/bin/python project/A3/eda/address_lookup.py
Exploration only. Output: project/A3/evidence/address_lookup.md.
"""
import re
from pathlib import Path

import pandas as pd

from sales_counts import RAW, eligible, load_sales

OUT = Path("project/A3/evidence/address_lookup.md")
ABBR = {"ST": "STREET", "AVE": "AVENUE", "AV": "AVENUE", "BLVD": "BOULEVARD", "RD": "ROAD",
        "PL": "PLACE", "DR": "DRIVE", "LN": "LANE", "CT": "COURT", "TPKE": "TURNPIKE",
        "PKWY": "PARKWAY", "TER": "TERRACE", "CRES": "CRESCENT", "HWY": "HIGHWAY"}


def norm(address: str) -> str:
    """Upper case, drop punctuation, '81ST' -> '81', 'ST' -> 'STREET'."""
    x = re.sub(r"[^A-Z0-9 -]", " ", str(address).upper())
    x = re.sub(r"\b(\d+)(ST|ND|RD|TH)\b", r"\1", x)
    return " ".join(ABBR.get(w, w) for w in x.split())


def main() -> None:
    p = pd.read_csv(RAW / "pluto/pluto_24v2.csv", usecols=["borough", "block", "lot", "address", "zipcode"],
                    low_memory=False)
    q = p[p["borough"] == "QN"].copy()
    q["key"] = q["address"].map(norm)
    sales, _ = eligible(load_sales(RAW / "2025_queens.xlsx"), q[["block", "lot", "zipcode", "address", "borough"]])
    sales["key"] = sales["ADDRESS"].map(norm)
    raw_equal = (sales["ADDRESS"].str.upper().str.split().str.join(" ")
                 == sales["address"].str.upper().str.split().str.join(" ")).mean()
    m = sales.merge(q[["key", "zipcode", "block", "lot"]].rename(columns={"block": "b", "lot": "l"}),
                    on=["key", "zipcode"], how="left")
    right = m[(m["b"] == m["block"]) & (m["l"] == m["lot"])].drop_duplicates(["block", "lot", "date", "price"])
    lines = ["# Address lookup", "",
             "Can the address on a 2025 eligible sale find its own PLUTO 24v2 lot?",
             "Script: `project/A3/eda/address_lookup.py`.", "",
             "| Method | Finds the right lot |", "|---|---|",
             f"| exact text match | {raw_equal:.1%} |",
             f"| cleaned address + ZIP (ordinals, ST → STREET, …) | {len(right) / len(sales):.1%} ({len(right):,} of {len(sales):,}) |",
             "", "The rest need a fuller address cleaner or NYC's geocoder (address → BBL), decided in A5."]
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

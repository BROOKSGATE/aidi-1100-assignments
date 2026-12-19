"""Part 2: the data contract and the import. Bad records never reach the clean data."""
import sqlite3
from pathlib import Path

import pandas as pd

from import_data import check_lots, check_sales, load

GOOD_LOT = {"borough": "QN", "block": 12389, "lot": 80, "address": "172-27 BROCHER ROAD",
            "zipcode": 11434, "bldgclass": "A1", "bldgarea": 1610, "lotarea": 4300,
            "numfloors": 2.5, "yearbuilt": 1930, "unitsres": 1, "numbldgs": 2}
GOOD_SALE = {"block": 12389, "lot": 80, "category": "01", "date": "2025-03-14", "price": 850000}


def lots(*changes):
    return pd.DataFrame([{**GOOD_LOT, **c} for c in changes])


def sales(*changes):
    return pd.DataFrame([{**GOOD_SALE, **c} for c in changes])


def test_good_lot_is_clean_with_its_bbl():
    clean, rejects = check_lots(lots({}))
    assert len(rejects) == 0
    assert clean.iloc[0]["bbl"] == "4123890080"
    assert clean.iloc[0]["zipcode"] == "11434"


def test_each_broken_lot_is_rejected_with_its_reason():
    clean, rejects = check_lots(lots({"zipcode": 1143}, {"lotarea": -50}, {"block": 0},
                                     {"yearbuilt": 2090}, {"lot": "x"}))
    assert len(clean) == 0
    reasons = " | ".join(rejects["reason"])
    for word in ["ZIP", "lotarea", "BBL", "yearbuilt"]:
        assert word in reasons
    assert len(rejects) == 5


def test_unknown_values_are_allowed_but_negative_ones_are_not():
    clean, rejects = check_lots(lots({"yearbuilt": 0, "numfloors": None, "address": None}))
    assert len(clean) == 1 and len(rejects) == 0


def test_lots_outside_queens_are_left_out_not_rejected():
    clean, rejects = check_lots(lots({"borough": "BK"}))
    assert len(clean) == 0 and len(rejects) == 0


def test_broken_sales_are_rejected_and_ineligible_ones_skipped():
    clean, rejects = check_sales(sales({}, {"date": "2025-13-45"}, {"price": "abc"},
                                       {"category": "05"}, {"price": 9_999}))
    assert len(clean) == 1
    assert clean.iloc[0]["bbl"] == "4123890080"
    assert len(rejects) == 2
    reasons = " | ".join(rejects["reason"])
    assert "date" in reasons and "price" in reasons


def test_rerun_adds_no_rows(tmp_path):
    db = tmp_path / "a5.sqlite"
    clean_lots, _ = check_lots(lots({}))
    clean_sales, _ = check_sales(sales({}))
    for _ in range(2):
        load(db, clean_lots, clean_sales)
    with sqlite3.connect(db) as con:
        assert con.execute("select count(*) from lots").fetchone()[0] == 1
        assert con.execute("select count(*) from sales").fetchone()[0] == 1


def test_a_sale_on_a_lot_without_a_clean_record_is_not_a_past_sale(tmp_path):
    db = tmp_path / "a5.sqlite"
    clean_lots, _ = check_lots(lots({}))
    clean_sales, _ = check_sales(sales({}, {"lot": 81}))
    load(db, clean_lots, clean_sales)
    with sqlite3.connect(db) as con:
        assert con.execute("select count(*) from past_sales").fetchone()[0] == 1


DATA = Path(__file__).resolve().parents[1] / "data"


def test_the_real_bad_lots_file_is_fully_rejected_with_reasons():
    clean, rejects = check_lots(pd.read_csv(DATA / "bad_lots.csv", dtype=str))
    assert len(clean) == 0 and len(rejects) == 4
    reasons = " | ".join(rejects["reason"])
    for word in ["ZIP", "lotarea", "BBL", "yearbuilt"]:
        assert word in reasons


def test_the_real_bad_sales_file_is_fully_rejected_with_reasons():
    clean, rejects = check_sales(pd.read_csv(DATA / "bad_sales.csv", dtype=str))
    assert len(clean) == 0 and len(rejects) == 2
    reasons = " | ".join(rejects["reason"])
    assert "date" in reasons and "price" in reasons

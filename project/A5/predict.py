"""Part 3 inference pipeline: address + proposed sale date -> class, probability, reasons.

address -> one lot (or a clear error) -> its data from the import (SQLite)
-> A4's features.py, unchanged -> the saved A4 model.
"""
import json
import re
import sqlite3
import sys
from functools import lru_cache
from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
A4 = ROOT / "project/A4"
DB = ROOT / "project/data/processed/a5.sqlite"
sys.path.insert(0, str(A4))
from features import build_features, comparison_sales, on_mega_lot  # noqa: E402  A4's code, not a copy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from import_data import address_key  # noqa: E402  the same cleaning the import stored

FIRST_DATE, LAST_DATE = "2025-01-02", "2026-01-01"  # a full 12 months of past sales in the data
HOME_CLASSES = ("A", "B", "C", "S")                  # 99.5% of the training homes
MIN_COMPARISON_SALES = 20                            # as in A4: fewer, and no label was made
ADDRESS = re.compile(r"^\s*(?P<street>[^,]+?)\s*,\s*QUEENS\s*,\s*NY\s+(?P<zip>\d{5})\s*$", re.IGNORECASE)
NUMBERS = ["bldgarea", "lotarea", "numfloors", "yearbuilt", "unitsres", "numbldgs"]


class PredictError(Exception):
    """A request the pipeline can't answer: an HTTP status, a code and a message the caller can act on."""

    def __init__(self, status, code, message, **extra):
        super().__init__(message)
        self.status, self.code, self.message, self.extra = status, code, message, extra


@lru_cache
def metadata() -> dict:
    return json.loads((A4 / "model/metadata.json").read_text())


@lru_cache
def model():
    return joblib.load(A4 / "model/model.joblib")


def connect():
    return sqlite3.connect(f"file:{DB}?mode=ro", uri=True)  # read only: serving never changes the data


def parse_date(text) -> pd.Timestamp:
    try:
        date = pd.Timestamp(str(text)) if re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(text)) else None
    except ValueError:
        date = None
    if date is None:
        raise PredictError(422, "invalid_date", "proposed_sale_date must be a real date in YYYY-MM-DD format.")
    if not FIRST_DATE <= date.strftime("%Y-%m-%d") <= LAST_DATE:
        raise PredictError(422, "date_out_of_range", f"proposed_sale_date must be from {FIRST_DATE} to "
                           f"{LAST_DATE}, where a full year of past sales exists.")
    return date


def find_lot(address: str) -> dict:
    """One lot, or PredictError for no lot (404) or several lots (409)."""
    match = ADDRESS.match(address or "")
    if not match:
        raise PredictError(422, "invalid_address", "Use '<house number> <street>, Queens, NY <5-digit ZIP>'.")
    street, zipcode = address_key(match["street"]), match["zip"]
    with connect() as con:
        con.row_factory = sqlite3.Row
        lots = [dict(r) for r in con.execute(
            "SELECT * FROM lots WHERE address_key = ? AND zipcode = ? ORDER BY bbl", (street, zipcode))]
    if not lots:
        raise PredictError(404, "address_not_found", f"No Queens lot matches '{street}' in ZIP {zipcode}. "
                           "Check the house number and street.")
    if len(lots) > 1:
        raise PredictError(409, "ambiguous_address", f"'{street}' in ZIP {zipcode} matches {len(lots)} lots. "
                           "Send the address of one lot.",
                           candidates=[{"bbl": l["bbl"], "bldgclass": l["bldgclass"]} for l in lots])
    return lots[0]


def pluto_record(lot: dict) -> dict:
    """The lot as A4 read it from PLUTO: numbers as floats, blanks as missing."""
    record = {c: float("nan") if lot[c] is None else float(lot[c]) for c in NUMBERS}
    return {**record, "zipcode": float(lot["zipcode"]), "bldgclass": lot["bldgclass"]}


def check_home(lot: dict, record: dict) -> None:
    if not str(lot["bldgclass"] or "").startswith(HOME_CLASSES):
        raise PredictError(422, "not_a_home", f"Lot {lot['bbl']} is building class {lot['bldgclass']}; "
                           "the model only covers one- to three-family homes.")
    if on_mega_lot(pd.Series(record)):
        raise PredictError(422, "not_a_home", f"Lot {lot['bbl']} has more than 3 homes or buildings; "
                           "the model only covers one- to three-family homes.")


def past_sales(zipcode: float, before: pd.Timestamp) -> pd.DataFrame:
    """Eligible sales in the ZIP dated before the proposed sale date, in the shape A4 used."""
    with connect() as con:
        sales = pd.read_sql("SELECT zipcode, date, bldgarea, unitsres, numbldgs FROM past_sales "
                            "WHERE zipcode = ? AND date < ?", con,
                            params=(str(int(zipcode)), before.strftime("%Y-%m-%d")))
    return sales.assign(zipcode=sales["zipcode"].astype(float), date=pd.to_datetime(sales["date"]),
                        **{c: pd.to_numeric(sales[c]).astype(float) for c in ["bldgarea", "unitsres", "numbldgs"]})


def features_for(address: str, sale_date) -> dict:
    """The serving path to features: what the parity test compares with A4's example."""
    return _features(find_lot(address), parse_date(sale_date))[0]


def _features(lot: dict, date: pd.Timestamp):
    record = pluto_record(lot)
    check_home(lot, record)
    past = past_sales(record["zipcode"], date)
    return build_features(record, date, past), len(comparison_sales(record["zipcode"], date, past))


def score(features: dict) -> float:
    row = pd.DataFrame([features])[metadata()["model_features"]]
    return float(model().predict_proba(row)[0, 1])


def reasons(features: dict, top: int = 3) -> list:
    """Each feature's push on the score (coefficient x scaled value); the largest, with direction."""
    steps = model()
    prepared = steps[:-1].transform(pd.DataFrame([features])[metadata()["model_features"]])
    prepared = prepared.toarray()[0] if hasattr(prepared, "toarray") else prepared[0]
    push = pd.Series(steps[-1].coef_[0] * prepared, index=steps[:-1].get_feature_names_out())
    owner = {name: next(f for f in metadata()["model_features"] if f in name.split("__", 1)[1]) for name in push.index}
    by_feature = push.groupby(owner).sum()
    by_feature = by_feature[by_feature != 0]
    biggest = by_feature.reindex(by_feature.abs().sort_values(ascending=False).index).head(top)
    return [f"{describe(name, features[name])} ({'raises' if p > 0 else 'lowers'} the chance)"
            for name, p in biggest.items()]


def describe(name: str, value) -> str:
    if isinstance(value, float) and pd.isna(value):
        return f"{name}: unknown"
    wording = {"size_vs_comparison": lambda v: f"size vs nearby homes sold: {v:.2f} times the typical",
               "lotarea": lambda v: f"lot area: {v:,.0f} sq ft",
               "area_per_unit": lambda v: f"floor area per home: {v:,.0f} sq ft",
               "numfloors": lambda v: f"floors: {v:g}",
               "age_at_sale": lambda v: f"age at sale: {v:.0f} years",
               "zipcode": lambda v: f"ZIP code: {v}",
               "bldgclass": lambda v: f"building class: {v}"}
    return wording[name](value)  # word only this feature: a ZIP or class is text, not a number


def predict(address: str, proposed_sale_date) -> dict:
    """The whole pipeline. Raises PredictError for a request it can't answer."""
    date = parse_date(proposed_sale_date)
    lot = find_lot(address)
    features, n_comparison = _features(lot, date)
    if n_comparison < MIN_COMPARISON_SALES:
        raise PredictError(422, "too_few_comparison_sales",
                           f"ZIP {lot['zipcode']} has {n_comparison} eligible sales in the 12 months before "
                           f"{date.strftime('%Y-%m-%d')}; the model needs at least {MIN_COMPARISON_SALES} "
                           "to know the typical price.")
    probability = score(features)
    meta = metadata()
    return {"address": address,
            "proposed_sale_date": date.strftime("%Y-%m-%d"),
            "bbl": lot["bbl"],
            "above_median": int(probability >= meta["decision_threshold"]),
            "probability": round(probability, 2),
            "top_reasons": reasons(features),
            "comparison_sales": n_comparison,
            "model_version": meta["model_version"],
            "experiment": meta["experiment"],
            "pluto_version": meta["pluto_version"]}

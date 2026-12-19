"""Part 3: address + date -> one lot -> A4's features.py -> saved model.

Needs the import to have run (project/data/processed/a5.sqlite).
"""
import json
import math
from pathlib import Path

import pytest

import predict
from predict import PredictError

EXAMPLE = json.loads((Path(__file__).resolve().parents[2] / "A4/model/example.json").read_text())
BROCHER = "172-27 Brocher Road, Queens, NY 11434"

pytestmark = pytest.mark.skipif(not predict.DB.exists(), reason="run project/A5/import_data.py first")


def error_of(address, date="2025-09-15"):
    with pytest.raises(PredictError) as caught:
        predict.predict(address, date)
    return caught.value


def test_parity_serving_features_equal_the_a4_example():
    """The most important test: serving builds exactly the features training built."""
    served = predict.features_for(BROCHER, EXAMPLE["sale_date"])
    assert served.keys() == EXAMPLE["features"].keys()
    for name, value in EXAMPLE["features"].items():
        assert served[name] == value or (math.isnan(served[name]) and math.isnan(value)), name


def test_good_request_gives_the_acceptance_response():
    answer = predict.predict(BROCHER, "2025-09-15")
    assert answer == {
        "address": BROCHER,
        "proposed_sale_date": "2025-09-15",
        "bbl": "4123890080",
        "above_median": 1,
        "probability": 0.73,
        "top_reasons": [
            "size vs nearby homes sold: 1.22 times the typical (raises the chance)",
            "lot area: 4,300 sq ft (raises the chance)",
            "floor area per home: 1,610 sq ft (lowers the chance)",
        ],
        "comparison_sales": 341,
        "model_version": "1.0.0",
        "experiment": "exp01-logistic",
        "pluto_version": "24v2",
    }


def test_probability_is_the_saved_models_exactly():
    assert predict.score(predict.features_for(BROCHER, "2025-09-15")) == pytest.approx(EXAMPLE["probability"], abs=1e-12)


def test_address_formats_clean_to_the_same_lot():
    for text in ["172-27 BROCHER RD, QUEENS, NY 11434", "172-27 brocher road,queens,ny 11434"]:
        assert predict.find_lot(text)["bbl"] == "4123890080"


def test_no_lot():
    e = error_of("999-99 Brocher Road, Queens, NY 11434")
    assert (e.status, e.code) == (404, "address_not_found")
    assert e.message == "No Queens lot matches '999-99 BROCHER ROAD' in ZIP 11434. Check the house number and street."


def test_several_lots():
    e = error_of("104-26 126th Street, Queens, NY 11419")
    assert (e.status, e.code) == (409, "ambiguous_address")
    assert e.message == "'104-26 126 STREET' in ZIP 11419 matches 2 lots. Send the address of one lot."
    assert e.extra == {"candidates": [{"bbl": "4095790019", "bldgclass": "A1"},
                                      {"bbl": "4095810021", "bldgclass": "B1"}]}


def test_no_zip():
    e = error_of("172-27 Brocher Road, Queens")
    assert (e.status, e.code) == (422, "invalid_address")
    assert e.message == "Use '<house number> <street>, Queens, NY <5-digit ZIP>'."


@pytest.mark.parametrize("date, code", [("2025-02-30", "invalid_date"), ("tomorrow", "invalid_date"),
                                        ("2026-03-01", "date_out_of_range"), ("2025-01-01", "date_out_of_range")])
def test_bad_dates(date, code):
    e = error_of(BROCHER, date)
    assert (e.status, e.code) == (422, code)


def test_edge_dates_are_allowed():
    for date in ["2025-01-02", "2026-01-01"]:
        assert predict.predict(BROCHER, date)["above_median"] in (0, 1)


def test_vacant_land_is_not_a_home():
    e = error_of("114-06 Bedell Street, Queens, NY 11434")
    assert (e.status, e.code) == (422, "not_a_home")
    assert e.message == "Lot 4121960022 is building class V0; the model only covers one- to three-family homes."


def test_a_lot_with_many_buildings_is_not_a_home():
    e = error_of("100-28 200th Street, Queens, NY 11423")
    assert (e.status, e.code) == (422, "not_a_home")


def test_only_sales_before_the_date_count():
    """Comparison sales depend on the date: only sales before it count."""
    early = predict.predict(BROCHER, "2025-03-01")["comparison_sales"]
    late = predict.predict(BROCHER, "2025-12-01")["comparison_sales"]
    assert early != late

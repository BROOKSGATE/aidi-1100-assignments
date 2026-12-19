"""Part 4/5: the endpoint. /add still works as in A2; /predict answers per the A5.md spec."""
import pytest
from fastapi.testclient import TestClient

import predict
from app.main import app

client = TestClient(app)
BROCHER = "172-27 Brocher Road, Queens, NY 11434"
pytestmark = pytest.mark.skipif(not predict.DB.exists(), reason="run project/A5/import_data.py first")


def post(address=BROCHER, date="2025-09-15"):
    return client.post("/predict", json={"address": address, "proposed_sale_date": date})


@pytest.mark.parametrize("a, b, total", [(2, 3, 5), (12, 8, 20), (-4, 4, 0)])
def test_add_still_works_as_in_a2(a, b, total):
    response = client.get("/add", params={"a": a, "b": b})
    assert response.status_code == 200 and response.json() == {"sum": total}


def test_add_keeps_fastapis_own_errors():
    response = client.get("/add", params={"a": "two", "b": 3})
    assert response.status_code == 422 and isinstance(response.json()["detail"], list)


def test_good_request_returns_the_acceptance_response():
    response = post()
    assert response.status_code == 200
    assert response.json() == {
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


PROBLEMS = [
    ("999-99 Brocher Road, Queens, NY 11434", "2025-09-15", 404,
     {"error": "address_not_found",
      "message": "No Queens lot matches '999-99 BROCHER ROAD' in ZIP 11434. Check the house number and street."}),
    ("104-26 126th Street, Queens, NY 11419", "2025-09-15", 409,
     {"error": "ambiguous_address",
      "message": "'104-26 126 STREET' in ZIP 11419 matches 2 lots. Send the address of one lot.",
      "candidates": [{"bbl": "4095790019", "bldgclass": "A1"}, {"bbl": "4095810021", "bldgclass": "B1"}]}),
    (BROCHER, "2025-02-30", 422,
     {"error": "invalid_date", "message": "proposed_sale_date must be a real date in YYYY-MM-DD format."}),
    (BROCHER, "2026-03-01", 422,
     {"error": "date_out_of_range",
      "message": "proposed_sale_date must be from 2025-01-02 to 2026-01-01, where a full year of past sales exists."}),
    ("172-27 Brocher Road, Queens", "2025-09-15", 422,
     {"error": "invalid_address", "message": "Use '<house number> <street>, Queens, NY <5-digit ZIP>'."}),
    ("114-06 Bedell Street, Queens, NY 11434", "2025-09-15", 422,
     {"error": "not_a_home",
      "message": "Lot 4121960022 is building class V0; the model only covers one- to three-family homes."}),
]


@pytest.mark.parametrize("address, date, status, detail", PROBLEMS)
def test_each_problem_request_returns_its_error(address, date, status, detail):
    response = post(address, date)
    assert response.status_code == status
    assert response.json() == {"detail": detail}


@pytest.mark.parametrize("body", [{}, {"address": BROCHER}, {"proposed_sale_date": "2025-09-15"},
                                  {"address": BROCHER, "proposed_sale_date": 20250915}])
def test_a_broken_body_gets_a_clear_422_not_a_crash(body):
    response = client.post("/predict", json=body)
    assert response.status_code == 422
    assert response.json()["detail"]["error"] in {"invalid_address", "invalid_date"}


def test_missing_database_gives_503_not_a_crash(monkeypatch, tmp_path):
    monkeypatch.setattr(predict, "DB", tmp_path / "missing.sqlite")
    response = post()
    assert response.status_code == 503
    assert response.json() == {"detail": {"error": "data_not_loaded",
                                          "message": "Run the import and mount a5.sqlite, then try again."}}

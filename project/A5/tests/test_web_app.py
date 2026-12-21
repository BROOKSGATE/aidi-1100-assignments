"""The web app: a page at / that calls /predict and shows the answer. /predict itself is unchanged."""
from pathlib import Path

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)
PAGE = Path(__file__).resolve().parents[1] / "app" / "static" / "index.html"


def test_home_page_is_served():
    response = client.get("/")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    assert "Queens Predict" in response.text


def test_page_has_the_two_inputs_predict_needs():
    html = client.get("/").text
    assert 'id="address"' in html and 'id="date"' in html


def test_page_calls_predict_and_nothing_else():
    html = PAGE.read_text()
    assert 'fetch("/predict"' in html
    assert "http://" not in html and "https://" not in html  # no outside scripts or fonts: works offline in Docker


def test_page_limits_dates_to_the_spec_range():
    html = client.get("/").text
    assert 'min="2025-01-02"' in html and 'max="2026-01-01"' in html


def test_page_handles_every_error_code_in_the_spec():
    html = PAGE.read_text()
    for code in ["address_not_found", "ambiguous_address", "invalid_date", "date_out_of_range",
                 "invalid_address", "not_a_home", "too_few_comparison_sales", "data_not_loaded"]:
        assert code in html, code


def test_page_is_not_in_the_api_docs():
    assert "/" not in client.get("/openapi.json").json()["paths"]

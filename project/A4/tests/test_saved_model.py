"""The A5 hand-off: the saved model and features.py must reproduce the saved example."""
import json
from pathlib import Path

import joblib
import pandas as pd
import pytest
from features import build_features

MODEL = Path(__file__).resolve().parents[1] / "model"


def read(name):
    return json.loads((MODEL / name).read_text())


def features_of(example):
    past = pd.DataFrame(example["past_sales"])
    past["date"] = pd.to_datetime(past["date"])
    return build_features(example["pluto_record"], example["sale_date"], past)


def test_raw_inputs_give_the_saved_features():
    example = read("example.json")
    assert features_of(example) == example["features"]


def test_saved_model_gives_the_saved_prediction():
    example, details = read("example.json"), read("metadata.json")
    row = pd.DataFrame([features_of(example)])[details["model_features"]]
    probability = joblib.load(MODEL / "model.joblib").predict_proba(row)[0, 1]
    assert probability == pytest.approx(example["probability"], abs=1e-9)
    assert int(probability >= details["decision_threshold"]) == example["prediction"]

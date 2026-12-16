"""Save what A5 needs: the model scored on the holdout, its details and one worked example.

Run from the repo root:  .venv/bin/python project/A4/save_model.py

Writes to project/A4/model/: model.joblib, metadata.json, example.json.
Trains the same way as score_holdout.py did: January-June 2025, settings from final.yaml.
"""
import json
from importlib.metadata import version

import joblib
import pandas as pd
import yaml

from build_table import RAW_FILES, ROOT, TABLE, eligible_sales, fingerprint, load_rows
from features import FEATURES, build_features, comparison_sales
from run_experiment import fit, probabilities
from score_holdout import FINAL, read_config

OUT = ROOT / "project/A4/model"
THRESHOLD = 0.5
PLUTO_FACTS = ["zipcode", "bldgclass", "bldgarea", "lotarea", "numfloors", "yearbuilt", "unitsres", "numbldgs"]
# The example request from A3.md Part 2.
EXAMPLE = {"address": "172-27 Brocher Road, Queens, NY 11434", "block": 12389, "lot": 80, "sale_date": "2025-09-15"}


def plain(values: dict) -> dict:
    """Numbers that JSON can write."""
    return {k: v.item() if hasattr(v, "item") else v for k, v in values.items()}


def worked_example(model, config) -> dict:
    """Raw inputs -> features -> prediction for one home. Past sales are only compared with, never scored."""
    pluto = pd.read_csv(RAW_FILES[2], usecols=["borough", "block", "lot", *PLUTO_FACTS], low_memory=False)
    lot = pluto[(pluto["borough"] == "QN") & (pluto["block"] == EXAMPLE["block"]) & (pluto["lot"] == EXAMPLE["lot"])]
    record = plain(lot[PLUTO_FACTS].iloc[0].to_dict())
    past = comparison_sales(record["zipcode"], EXAMPLE["sale_date"], eligible_sales())
    features = plain(build_features(record, EXAMPLE["sale_date"], past))
    probability = float(probabilities(model, config, pd.DataFrame([features])).iloc[0])
    past = past[["zipcode", "date", "bldgarea", "unitsres", "numbldgs"]].assign(date=past["date"].dt.strftime("%Y-%m-%d"))
    return {**EXAMPLE, "pluto_record": record, "features": features, "probability": probability,
            "prediction": int(probability >= THRESHOLD), "n_comparison_sales": len(past),
            "past_sales": past.to_dict("list")}


def main() -> None:
    final = yaml.safe_load(FINAL.read_text())
    config = read_config(final["experiment"])
    rows = load_rows()
    model = fit(config, final["tuned"], rows)

    OUT.mkdir(exist_ok=True)
    joblib.dump(model, OUT / "model.joblib")
    details = {
        "model_version": "1.0.0",
        "experiment": final["experiment"],
        "model": config["model"],
        "settings": final["tuned"],
        "trained_on": {"from": str(rows["sale_date"].min().date()), "to": str(rows["sale_date"].max().date()),
                       "homes": len(rows)},
        "pluto_version": "24v2",
        "features_py_returns": FEATURES,
        "model_features": config["features"],  # in the order the model gets them
        "decision_threshold": THRESHOLD,
        "table_sha256": fingerprint(TABLE),
        "model_sha256": fingerprint(OUT / "model.joblib"),
        "holdout": "project/A4/experiments/holdout.md",
        "packages": {p: version(p) for p in ("scikit-learn", "pandas", "numpy", "joblib")},
    }
    (OUT / "metadata.json").write_text(json.dumps(details, indent=1) + "\n")
    example = worked_example(model, config)
    (OUT / "example.json").write_text(json.dumps(example, indent=1, allow_nan=False) + "\n")
    print(f"Saved to {OUT.relative_to(ROOT)}: {example['address']} on {example['sale_date']} "
          f"-> {example['prediction']} ({example['probability']:.1%})")


if __name__ == "__main__":
    main()

"""Run one experiment from its config and save the results next to it.

Run from the repo root:
  .venv/bin/python project/A4/run_experiment.py project/A4/experiments/exp00-size-rule/config.yaml

Saves metrics.csv (one row per fold) and updates experiments/results.csv (one row
per experiment). Uses January-June 2025 only; the holdout stays closed.
"""
import subprocess
import sys
from pathlib import Path

import pandas as pd
import yaml
from sklearn.metrics import roc_auc_score

from build_table import HOLDOUT_START, ROOT, TABLE, fingerprint, load_rows

RESULTS = ROOT / "project/A4/experiments/results.csv"


def size_rule(train, test, config):
    """The benchmark learns nothing: the score is the home's size vs its comparison homes."""
    return test["size_vs_comparison"].fillna(config["settings"]["missing_ratio"])


MODELS = {"size_rule": size_rule}


def monthly_folds(rows: pd.DataFrame, test_months: list[int]):
    """Train on every month before the test month: Jan -> Feb, ..., Jan-May -> Jun."""
    month = rows["sale_date"].dt.month
    for m in test_months:
        train, test = rows[month < m], rows[month == m]
        assert train["sale_date"].max() < test["sale_date"].min(), "a fold trains on later sales"
        yield m, train, test


def score_fold(test_month, train, test, scores) -> dict:
    top = scores.sort_values(ascending=False, kind="stable").index[:round(len(test) * 0.2)]
    return {"train_months": f"1-{test_month - 1}", "test_month": test_month,
            "train_rows": len(train), "test_rows": len(test),
            "share_of_1s": test["label"].mean(),
            "roc_auc": roc_auc_score(test["label"], scores),
            "top_20_share_of_1s": test.loc[top, "label"].mean()}


def code_version(config_path: Path) -> str:
    """The git commit, marked when the code or config has changes not in it."""
    def git(*args):
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()

    changed = git("status", "--porcelain", "--", "project/A4/*.py", str(config_path))
    return git("rev-parse", "--short", "HEAD") + ("+uncommitted" if changed else "")


def update_results(config: dict, metrics: pd.DataFrame, version: str) -> None:
    row = {"experiment": config["name"], "parent": config["parent"], "change": config["change"],
           "mean_roc_auc": metrics["roc_auc"].mean(), "lowest_fold": metrics["roc_auc"].min(),
           "highest_fold": metrics["roc_auc"].max(),
           "mean_top_20_share_of_1s": metrics["top_20_share_of_1s"].mean(),
           "git_commit": version, "verdict": ""}
    old = pd.read_csv(RESULTS, keep_default_na=False) if RESULTS.exists() else pd.DataFrame(columns=list(row))
    same = old["experiment"] == config["name"]
    if same.any():
        row["verdict"] = old.loc[same, "verdict"].iloc[0]  # written by a person, so keep it
    table = pd.concat([old[~same], pd.DataFrame([row])]).sort_values("experiment")
    table.to_csv(RESULTS, index=False, float_format="%.4f")


def main(config_path: Path) -> None:
    config = yaml.safe_load(config_path.read_text())
    if fingerprint(TABLE) != config["table_sha256"]:
        sys.exit("The table isn't the one named in the config. Rebuild it with build_table.py.")
    rows = load_rows()
    assert rows["sale_date"].max() < pd.Timestamp(HOLDOUT_START), "holdout rows were loaded"

    version = code_version(config_path)
    model = MODELS[config["model"]]
    metrics = pd.DataFrame([score_fold(m, train, test, model(train, test, config))
                            for m, train, test in monthly_folds(rows, config["test_months"])])

    out = config_path.parent / "metrics.csv"
    before = out.read_text() if out.exists() else None
    metrics.to_csv(out, index=False, float_format="%.4f")
    update_results(config, metrics, version)

    print(metrics.round(3).to_string(index=False))
    print(f"{config['name']}: mean ROC AUC {metrics['roc_auc'].mean():.3f} "
          f"({metrics['roc_auc'].min():.3f} to {metrics['roc_auc'].max():.3f}), code {version}")
    if before is not None:
        print("Same scores as the saved run." if before == out.read_text() else "DIFFERENT from the saved run.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]).resolve())

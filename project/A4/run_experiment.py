"""Run one experiment from its config and save the results next to it.

Run from the repo root:
  .venv/bin/python project/A4/run_experiment.py project/A4/experiments/exp00-size-rule/config.yaml

Saves next to the config: metrics.csv (one row per fold) and, for a trained model,
tries.csv (every setting tried), calibration.csv, importance.json and best.json.
Updates experiments/results.csv (one row per experiment).
Uses January-June 2025 only; the holdout stays closed.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import yaml
from sklearn.metrics import brier_score_loss, roc_auc_score

from build_table import HOLDOUT_START, ROOT, TABLE, fingerprint, load_rows
from models import MODELS, sample_settings

RESULTS = ROOT / "project/A4/experiments/results.csv"


def size_rule(rows, config) -> pd.Series:
    """The benchmark learns nothing: the score is the home's size vs its comparison homes."""
    return rows["size_vs_comparison"].fillna(config["settings"]["missing_ratio"])


def fit(config, tuned, rows):
    return MODELS[config["model"]]["build"](config, tuned).fit(rows[config["features"]], rows["label"])


def probabilities(model, config, rows) -> pd.Series:
    return pd.Series(model.predict_proba(rows[config["features"]])[:, 1], index=rows.index)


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
    if not (ROOT / ".git").exists():  # e.g. downloaded from GitHub as a ZIP
        return "no-git+uncommitted"

    def git(*args):
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()

    changed = git("status", "--porcelain", "--", "project/A4/*.py", str(config_path))
    return git("rev-parse", "--short", "HEAD") + ("+uncommitted" if changed else "")


def update_results(config: dict, metrics: pd.DataFrame, version: str) -> None:
    row = {"experiment": config["name"], "parent": config["parent"], "change": config["change"],
           "mean_roc_auc": metrics["roc_auc"].mean(), "lowest_fold": metrics["roc_auc"].min(),
           "highest_fold": metrics["roc_auc"].max(),
           "mean_top_20_share_of_1s": metrics["top_20_share_of_1s"].mean(),
           "mean_brier_score": f"{metrics['brier_score'].mean():.4f}" if "brier_score" in metrics else "",
           "git_commit": version, "verdict": ""}
    old = pd.read_csv(RESULTS, keep_default_na=False) if RESULTS.exists() else pd.DataFrame(columns=list(row))
    same = old["experiment"] == config["name"]
    if same.any():
        row["verdict"] = old.loc[same, "verdict"].iloc[0]  # written by a person, so keep it
    table = pd.concat([old[~same], pd.DataFrame([row])])[list(row)].sort_values("experiment")
    table.to_csv(RESULTS, index=False, float_format="%.4f")


def search(config, folds) -> tuple[dict, pd.DataFrame]:
    """Score every setting on the same folds. Returns the best one and the full list, best first."""
    settings = sample_settings(config)
    means = [np.mean([roc_auc_score(test["label"], probabilities(fit(config, tuned, train), config, test))
                      for _, train, test in folds]) for tuned in settings]
    tries = pd.DataFrame(settings).assign(mean_roc_auc=means)
    tries = tries.sort_values("mean_roc_auc", ascending=False, kind="stable")
    return settings[tries.index[0]], tries


def shuffled_label_auc(config, tuned, folds, shuffles: int = 40) -> float:
    """Trained on shuffled labels a model can learn nothing, so this should be about 0.5.

    One shuffle can land anywhere from about 0.42 to 0.58, so take the mean of many.
    """
    rng = np.random.default_rng(0)
    return float(np.mean([
        roc_auc_score(test["label"], probabilities(
            fit(config, tuned, train.assign(label=rng.permutation(train["label"]))), config, test))
        for _ in range(shuffles) for _, train, test in folds]))


def calibration(labels: pd.Series, scores: pd.Series) -> pd.DataFrame:
    """Of the homes given about 70%, did about 70% sell above? Five equal groups, all test months."""
    groups = pd.qcut(scores, 5, labels=["lowest", "2", "3", "4", "highest"])
    return pd.DataFrame({"label": labels, "score": scores}).groupby(groups, observed=True).agg(
        homes=("label", "size"), average_prediction=("score", "mean"), real_share_of_1s=("label", "mean"))


def main(config_path: Path) -> None:
    config = yaml.safe_load(config_path.read_text())
    if fingerprint(TABLE) != config["table_sha256"]:
        sys.exit("The table isn't the one named in the config. Rebuild it with build_table.py.")
    rows = load_rows()
    assert rows["sale_date"].max() < pd.Timestamp(HOLDOUT_START), "holdout rows were loaded"

    version = code_version(config_path)
    folds = list(monthly_folds(rows, config["test_months"]))
    out = config_path.parent
    if config["model"] == "size_rule":
        scores = {m: size_rule(test, config) for m, _, test in folds}
    else:
        tuned, tries = search(config, folds)
        scores = {m: probabilities(fit(config, tuned, train), config, test) for m, train, test in folds}
        shuffled = shuffled_label_auc(config, tuned, folds)
        tries.to_csv(out / "tries.csv", index=False, float_format="%.5f")
        pooled = calibration(pd.concat([t["label"] for _, _, t in folds]), pd.concat(scores.values()))
        pooled.to_csv(out / "calibration.csv", index_label="group", float_format="%.4f")
        explain = MODELS[config["model"]]["explain"]
        importance = explain(fit(config, tuned, rows), rows[config["features"]])
        (out / "importance.json").write_text(json.dumps(importance, indent=1) + "\n")
        (out / "best.json").write_text(json.dumps(
            {"settings": tuned, "tries": len(tries), "shuffled_label_roc_auc": round(shuffled, 4)}, indent=1) + "\n")
        print(f"Best of {len(tries)} tries: {tuned}. Shuffled labels: {shuffled:.3f}")
        print(pooled.round(3).to_string(), "\n")

    metrics = pd.DataFrame([score_fold(m, train, test, scores[m]) for m, train, test in folds])
    if config["model"] != "size_rule":  # a size ratio isn't a probability, so it gets no Brier score
        metrics["brier_score"] = [brier_score_loss(test["label"], scores[m]) for m, _, test in folds]

    saved = out / "metrics.csv"
    before = saved.read_text() if saved.exists() else None
    metrics.to_csv(saved, index=False, float_format="%.4f")
    update_results(config, metrics, version)

    print(metrics.round(3).to_string(index=False))
    print(f"{config['name']}: mean ROC AUC {metrics['roc_auc'].mean():.3f} "
          f"({metrics['roc_auc'].min():.3f} to {metrics['roc_auc'].max():.3f}), code {version}")
    if before is not None:
        print("Same scores as the saved run." if before == saved.read_text() else "DIFFERENT from the saved run.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(Path(sys.argv[1]).resolve())

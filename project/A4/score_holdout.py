"""Score the chosen model and the benchmark on July-December 2025. Once.

Practise on June (the holdout stays closed, nothing is saved):
  .venv/bin/python project/A4/score_holdout.py
The real run, after the human says "approved":
  .venv/bin/python project/A4/score_holdout.py --open-holdout

The real run trains on January-June with the settings in experiments/final.yaml and
writes experiments/holdout.md. It refuses to run if that file exists, or if the code
or config has changes that aren't committed.
"""
import json
import sys
from datetime import date

import pandas as pd
import yaml
from sklearn.metrics import brier_score_loss, roc_auc_score

from build_table import ROOT, TABLE, fingerprint, load_rows
from run_experiment import calibration, code_version, fit, probabilities, size_rule

EXPERIMENTS = ROOT / "project/A4/experiments"
FINAL = EXPERIMENTS / "final.yaml"
LOG = EXPERIMENTS / "holdout.md"
SCORES = ROOT / "project/data/processed/holdout_scores.csv"  # not in git; saves scoring twice


def read_config(name: str) -> dict:
    return yaml.safe_load((EXPERIMENTS / name / "config.yaml").read_text())


def top_20_share(labels: pd.Series, scores: pd.Series) -> float:
    top = scores.sort_values(ascending=False, kind="stable").index[:round(len(scores) * 0.2)]
    return labels.loc[top].mean()


def report(test: pd.DataFrame, model: pd.Series, rule: pd.Series, name: str) -> str:
    y = test["label"]
    lines = [f"{len(test):,} homes, {y.mean():.1%} are `1`. Homes on shared mega-lots aren't scored.", "",
             f"| | {name} | Size-rule benchmark |", "|---|---|---|",
             f"| ROC AUC | {roc_auc_score(y, model):.4f} | {roc_auc_score(y, rule):.4f} |",
             f"| Share of `1`s in the top 20% | {top_20_share(y, model):.1%} | {top_20_share(y, rule):.1%} |",
             f"| Brier score | {brier_score_loss(y, model):.4f} | not a probability |", "",
             f"| Month | Homes | {name} ROC AUC | Benchmark ROC AUC |", "|---|---|---|---|"]
    for month, g in test.groupby(test["sale_date"].dt.month):
        lines.append(f"| {month} | {len(g)} | {roc_auc_score(g['label'], model[g.index]):.4f} "
                     f"| {roc_auc_score(g['label'], rule[g.index]):.4f} |")
    lines += ["", "| Group | Homes | Average prediction | Real share of `1`s |", "|---|---|---|---|"]
    lines += [f"| {k} | {r.homes:.0f} | {r.average_prediction:.1%} | {r.real_share_of_1s:.1%} |"
              for k, r in calibration(y, model).iterrows()]
    return "\n".join(lines)


def main(open_holdout: bool) -> None:
    final = yaml.safe_load(FINAL.read_text())
    config = read_config(final["experiment"])
    best = json.loads((EXPERIMENTS / final["experiment"] / "best.json").read_text())
    if final["tuned"] != best["settings"]:
        sys.exit("final.yaml doesn't match the experiment's best settings.")
    if fingerprint(TABLE) != config["table_sha256"]:
        sys.exit("The table isn't the one the model was chosen on. Rebuild it with build_table.py.")

    train = load_rows()
    if open_holdout:
        if LOG.exists():
            sys.exit("The holdout has already been scored. See experiments/holdout.md.")
        version = code_version(FINAL)
        if version.endswith("+uncommitted"):
            sys.exit("Commit the code and final.yaml first.")
        test = load_rows(open_holdout=True)
    else:
        june = train["sale_date"].dt.month == 6
        train, test = train[~june], train[june]

    assert train["sale_date"].max() < test["sale_date"].min(), "trained on later sales"
    model = probabilities(fit(config, final["tuned"], train), config, test)
    rule = size_rule(test, read_config("exp00-size-rule"))
    text = report(test, model, rule, final["experiment"])

    if open_holdout:
        LOG.write_text(f"# Holdout: July–December 2025, scored once\n\n"
                       f"Scored {date.today()} with commit {version}, by `project/A4/score_holdout.py`.\n"
                       f"Trained on {len(train):,} homes, January–June 2025. "
                       f"Model chosen before this run: `{final['experiment']}`.\n\n{text}\n")
        test[["block", "lot", "sale_date", "label"]].assign(model=model, size_rule=rule).to_csv(SCORES, index=False)
    else:
        print("PRACTICE on June. The holdout is closed.\n")
    print(text)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--open-holdout"]):
        sys.exit(__doc__)
    main(open_holdout=bool(sys.argv[1:]))

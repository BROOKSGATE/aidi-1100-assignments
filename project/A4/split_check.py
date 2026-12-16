"""Compare January-June with July-December 2025: share of `1`s and PSI. Scores no model.

Run from the repo root:  .venv/bin/python project/A4/split_check.py
Writes project/A4/evidence/split_check.md
"""
import numpy as np
import pandas as pd

from build_table import ROOT, load_rows

OUT = ROOT / "project/A4/evidence/split_check.md"
CHECKED = {"size_vs_comparison": "Size vs comparison homes", "lotarea": "Lot area",
           "bldgarea": "Floor area", "age_at_sale": "Age at sale",
           "comparison_median": "Comparison median (not a feature)"}


def psi(before: pd.Series, after: pd.Series, bins: int = 10) -> float:
    """How far values moved between two periods. Same method as A3's eda/data_check.py."""
    before, after = before.dropna(), after.dropna()
    edges = np.unique(np.quantile(before, np.linspace(0, 1, bins + 1)))
    edges[0], edges[-1] = -np.inf, np.inf
    a = np.histogram(before, edges)[0] / len(before) + 1e-6
    b = np.histogram(after, edges)[0] / len(after) + 1e-6
    return float(np.sum((a - b) * np.log(a / b)))


def main() -> None:
    dev, hold = load_rows(), load_rows(open_holdout=True)
    months = [g for _, g in hold.groupby(hold["sale_date"].dt.month)]
    lines = ["# Split check", "", "Written by `project/A4/split_check.py`; don't edit by hand. "
             "Labelled 2025 rows without shared mega-lots. It scores no model.", "",
             "## Share of `1`s", "", "| Period | Homes | Share of `1`s |", "|---|---|---|"]
    for name, rows in [("January–June", dev), ("July–December", hold)]:
        lines.append(f"| {name} | {len(rows):,} | {rows['label'].mean():.1%} |")
    shares = [g["label"].mean() for g in months]
    lines += ["", f"July–December by month: {min(shares):.1%} to {max(shares):.1%}", "",
              "## PSI against January–June", "", "Under 0.1 little change; 0.1–0.25 some; over 0.25 large.", "",
              "| | July–December | Lowest month | Highest month | Median, January–June | Median, July–December |",
              "|---|---|---|---|---|---|"]
    for column, name in CHECKED.items():
        monthly = [psi(dev[column], g[column]) for g in months]
        lines.append(f"| {name} | {psi(dev[column], hold[column]):.3f} | {min(monthly):.3f} | {max(monthly):.3f} "
                     f"| {dev[column].median():,.6g} | {hold[column].median():,.6g} |")
    OUT.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

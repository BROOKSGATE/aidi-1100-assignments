# A4 plan

Every requirement in the [brief](brief.md), in working order. Status: ⬜ to do,
🟡 in progress, ✅ done. Update when a step is approved.

## Marks

| Weight | What earns it | Rows below |
|---|---|---|
| 30% | Spec and decisions: a spec the code follows, comparisons that each answer a question, a justified model choice, A3 changes explained | 1.x, 4.x |
| 30% | Verification: reference counts match or are explained; holdout used once; each comparison reruns from its config | 2.4, 3.x |
| 20% | Working implementation: one command rebuilds the table, runs reproduce, Part 5 files load | 2.x, 3.x, 5.x |
| 20% | Explanation: recording + follow-up questions | R.x |

## Steps

| # | Requirement | Who | After | Goes in | Status |
|---|---|---|---|---|---|
| 1.1 | Compare the brief with A3's decisions | Agent, you decide | — | chat, `A4.md` Part 1 | ✅ 2026-12-15 |
| 1.2 | Spec: intent, scope, exclusions, acceptance checks, A3 changes | Agent drafts, you approve | 1.1 | `A4.md` Part 1 | ✅ 2026-12-15 |
| 2.1 | Agree the code layout and what gets tested; install packages | Agent, you approve | 1.2 | `requirements.txt` | ✅ 2026-12-15 |
| 2.2 | Feature module: PLUTO record + sale date + past sales → features | Agent | 2.1 | `features.py` | ✅ 2026-12-15, 9 tests |
| 2.3 | One command: raw files → eligible sales → PLUTO join → labels → features | Agent | 2.2 | `build_table.py`, `labels.py` | ✅ 2026-12-15 |
| 2.4 | Match the reference counts; list prices recorded on several lots | Agent | 2.3 | `evidence/table_check.md` | ✅ all match |
| 3.1 | Config-driven runner: YAML in, results saved next to it | Agent | 2.4 | `experiments/` | ✅ 2026-12-15 |
| 3.2 | Run 0: size-rule benchmark | Agent | 3.1 | `experiments/` | ✅ mean ROC AUC 0.748 |
| 3.3 | Runs 1–4, one at a time, expectation written first | Agent, you agree each expectation | 3.2 | `experiments/` | ✅ run 1: 0.777, run 2: 0.775; run 1 represents logistic regression; run 3: 0.776, run 4: 0.776; run 3 represents CatBoost |
| 3.4 | Choose the model with decision 0004; freeze its config | Agent shows, you decide | 3.3 | `experiments/final.yaml` | ✅ 2026-12-15, logistic regression (run 1) |
| 3.5 | Score July–December once: chosen model and benchmark | Agent, after you say "approved" | 3.4 | `experiments/holdout.md` | ✅ 2026-12-15, ROC AUC 0.794 (benchmark 0.763) |
| 4.1 | Results table: config name, ROC AUC, one line each | Agent drafts, you trim | 3.5 | `A4.md` Part 4 | ✅ 2026-12-15 |
| 4.2 | Each comparison: expected, happened, why | 〃 | 3.5 | 〃 | ✅ 2026-12-15 |
| 4.3 | Chosen model: why, and its holdout score | 〃 | 3.5 | 〃 | ✅ 2026-12-15 |
| 4.4 | Explainability: coefficients or SHAP; does it make sense for a Queens home? | 〃 | 3.4 | 〃 | ✅ 2026-12-15 |
| 4.5 | Splits: class share and PSI on 2–3 key features; what it means for A5 | 〃 | 2.4 | 〃 | ✅ 2026-12-15 |
| 4.6 | What changed from A3, and why | 〃 | 3.5 | 〃 | ✅ 2026-12-15 |
| 5.1 | Trained model + metadata: version, training dates, PLUTO version, feature order, 0.5 cut-off | Agent | 3.5 | `model/` | ✅ 2026-12-15 |
| 5.2 | Feature module imports on its own | Agent | 2.2 | test | ✅ 2026-12-15 |
| 5.3 | One saved example: raw inputs, features, prediction | Agent | 5.1 | `model/` | ✅ 2026-12-15 |
| F.1 | Final check: jot notes, ≤4 per point, every acceptance check passes | Agent | 5.3 | `A4.md` | ✅ 2026-12-15, `evidence/final_check.md` |
| F.2 | Push, then submit the repo link | Agent pushes after you say so; you submit | F.1 | GitHub, course site | 🟡 pushed 2026-12-15; you submit |
| R.1 | Recording ≤10 min, screen + voice + face: run the pipeline, show checks passing, experiments, chosen model | You | F.1 | video | ⬜ |

# Experiments

How to run, record and compare model runs in A4, so a result can be repeated
and trusted. Terms are in the [glossary](GLOSSARY.md). If the A4 brief says
something different, the brief wins.

## Before the first experiment

- Write the winner rule and the metrics down first ([decision 0004](decisions/0004-winner-rule-and-served-model.md)). Changing them after seeing scores is picking the answer you like.
- When a model has two runs, the later run replaces the earlier one only if its mean ROC AUC is higher and it wins at least 4 of the 5 folds. Otherwise the earlier run represents that model in decision 0004's comparison. Set 2026-12-15, before any score.
- Fix the 5 **monthly folds** once. Every model and the **size-rule benchmark** are scored on the same rows.
- Name each **dataset version** (e.g. `v1-no-megalots`) and use that name in every config.
- Record the SHA-256 (a file fingerprint) of each raw data file. NYC can reissue a workbook under the same name.

## What each number decides

| Question for the analyst | Number | Rule |
|---|---|---|
| Is the model worth using? | ROC AUC against the **size-rule benchmark** | At least 0.02 higher on average and better in at least 4 of 5 folds |
| Which homes first? | ROC AUC | The only number that picks the winner, by the winner rule |
| Is the top of the list good? | Share of real `1`s in the 20% of homes scored highest | Report it next to the share of `1`s in all homes (about 54%). No pass mark: in one month it can move about 8 points by chance |
| Can I trust "70%"? | **Brier score** and **calibration** in five equal groups, all 5 test months together | Brier score below 0.248 (always saying 54%); each group's average prediction within 5 points of its real share of `1`s |
| Yes or no? | Cut-off | `1` from 0.5 up; always show the probability too |

If a check fails:

- **Neither model beats the size rule:** say so, then look at the data and features again. It is a valid finding. Don't lower the margin.
- **Good ranking, poor probabilities:** correct the probabilities using January–June data only, or show the analyst a ranking instead of a percentage.

## One experiment

1. **Say what you expect:** one line, "I think X will help because Y".
2. **Change one thing** from a named parent experiment: the **dataset version** or the model, not both. One tuning search counts as one change.
3. **Write the config** before running.
4. **Run it** from the config alone, with no settings typed by hand.
5. **Save the results** and add one row to the results table, including runs that failed or got worse.
6. **Explain the score** (checks below) before planning the next one.

## What gets saved

Plain files in git. No MLflow: one person and a few dozen runs don't need it.

| File in `project/A4/experiments/` | Holds |
|---|---|
| `expNN-name/config.yaml` | name, parent, the one change, expectation, data fingerprints, row filters, features, folds, model, settings or search ranges, number of tries, seed |
| `expNN-name/metrics.csv` | one row per fold: training months, test month, rows, share of `1`s, ROC AUC, top-20% share, Brier score |
| `expNN-name/importance.json` | coefficients, or CatBoost importance and SHAP |
| `results.csv` | one row per experiment: parent, change, mean AUC, lowest and highest fold, mean top-20% share, mean Brier score, git commit, verdict |

Commit the code before a run you plan to keep, so its git commit matches what ran.

## Rules inside each fold

- Anything learned from data is fitted on that fold's training months only: fill-in medians, scaling, rare-class grouping, encoding, feature selection, tuning choices that look at the target.
- Select features before tuning, on the training months, so the search doesn't tune around a feature that is then dropped.
- Overlap limit for logistic regression: rank correlation 0.7, VIF 5 (measured with the ZIP columns in). Above either, keep one of the pair or say why not.
- If selection runs per fold, report how much the chosen features differ between folds. A feature picked in one fold only is probably noise.
- The test month may hold a building class or ZIP the training months never had. The pipeline must handle it, not crash.
- A **comparison window** may reach back into earlier months; it must end the day before the sale.

## Checks before trusting a score

- [ ] Every fold's training dates are before its test dates
- [ ] Compared with the benchmark on the same rows
- [ ] All 5 fold scores shown, not only the average. One fold has about 600 sales, so chance alone moves its AUC by about ±0.02
- [ ] The top features make sense. A surprisingly strong one is treated as **leakage** until explained
- [ ] Shuffled-label check, once per model type: train on shuffled labels; AUC should fall to about 0.5. If not, something leaks
- [ ] Re-running the config gives the same numbers
- [ ] **Calibration** looked at: of the homes given about 70%, did about 70% sell above? ROC AUC can't show this, and the analyst sees the probability

The best score out of many tries is partly luck, so it is a little too high.
Say how many tries were made when reporting it.

## Holdout lock

- The data loader returns the **development period** by default. Loading the **holdout** needs an explicit flag.
- Data checks count too: a table that guides a choice uses development rows only. (A3 slip: a full-year table gave 23 building classes; January–June has 18.)
- Before opening it, commit the final config and get the human's "approved".
- Open it once. Score the chosen model and the benchmark in that one run, with the winner already named. The runner-up isn't scored, so nobody can ask whether the holdout helped choose. Log the date, git commit and scores in `project/A4/experiments/holdout.md`.
- If the code crashed before any score was shown, fix it, log it and run again.

**If the holdout score is much lower than the folds:** report it and explain
it (**drift**, sampling, overfitting, or a bug). Don't retune and score again:
by then the holdout has been used to make a choice and is no longer a fair
test. If a real bug is found, fix it, report both scores and say why.

## Where the lectures differ from this project

| Lecture idea | Here | Why |
|---|---|---|
| Stratified folds; an out-of-sample set mixed across time | Monthly folds, July–December **holdout** | The brief rules out a random split: it trains on later sales |
| Try several framings or metrics, keep the best score | One label, one primary metric | The brief fixes both |
| Final train on everything, then wait for new data | Serve the model that was scored | No 2026 data to check a retrained model on |

Based on the AIDI 1100 lectures of Nov 5, 10, 12 and 17 (config per
experiment, saved results, fold spread, calibration). The shuffled-label check
and the holdout lock are additions.

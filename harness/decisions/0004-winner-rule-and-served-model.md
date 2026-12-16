# CatBoost must clearly win, and A5 serves the model that was scored

CatBoost replaces logistic regression only if its ROC AUC is at least 0.02 higher on average across the 5 monthly folds and it wins in at least 4 of them; otherwise logistic regression is used because it is easier to explain. A model is worth using at all only if it beats the size-rule benchmark by that same margin. The rule is set before any model is trained, so the scores can't influence it. The chosen model is then fitted on January–June 2025 with its settings frozen, scored once on the holdout, and that exact model is what A5 serves. Decided 2026-12-15.

## Considered Options

- Highest average AUC wins: one fold has about 600 sales, so chance alone moves its AUC by about ±0.02 (estimate at AUC 0.75); a tiny lead could be luck.
- Retrain on all of 2025 before serving (the lectures' "final train"): uses more and newer sales, but there is no later data to score that model on, so we couldn't say how good the served model is.

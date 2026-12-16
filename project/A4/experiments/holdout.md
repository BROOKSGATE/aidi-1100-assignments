# Holdout: July–December 2025, scored once

Scored 2026-12-15 with commit a37c280, by `project/A4/score_holdout.py`.
Trained on 3,723 homes, January–June 2025. Model chosen before this run: `exp01-logistic`.

4,119 homes, 53.1% are `1`. Homes on shared mega-lots aren't scored.

| | exp01-logistic | Size-rule benchmark |
|---|---|---|
| ROC AUC | 0.7943 | 0.7630 |
| Share of `1`s in the top 20% | 85.3% | 84.3% |
| Brier score | 0.1854 | not a probability |

| Month | Homes | exp01-logistic ROC AUC | Benchmark ROC AUC |
|---|---|---|---|
| 7 | 699 | 0.7875 | 0.7529 |
| 8 | 626 | 0.7826 | 0.7480 |
| 9 | 680 | 0.8026 | 0.7662 |
| 10 | 741 | 0.8245 | 0.7822 |
| 11 | 610 | 0.7669 | 0.7450 |
| 12 | 763 | 0.7969 | 0.7772 |

| Group | Homes | Average prediction | Real share of `1`s |
|---|---|---|---|
| lowest | 824 | 21.0% | 16.3% |
| 2 | 824 | 39.2% | 37.0% |
| 3 | 823 | 53.9% | 54.4% |
| 4 | 824 | 68.1% | 72.3% |
| highest | 824 | 84.7% | 85.3% |

## Reading it

- Expected about 0.77 and +0.02 over the size rule; got 0.794 and +0.031, ahead in all 6 months
- Why higher: these months were easier to rank for both. The benchmark learns nothing, yet it also rose by 0.015 (0.748 on the folds to 0.763 here). The model's lead barely moved (+0.028 to +0.031). It also trained on more homes (3,723) than in any fold, which may have helped a little
- Checked from the saved scores, without scoring again: ROC AUC counted pair by pair is the same 0.794; shuffled labels give 0.501; resampling the homes 2,000 times puts 95% of the model's scores between 0.781 and 0.808, and of its lead between 0.023 and 0.039
- Nothing was changed after this score

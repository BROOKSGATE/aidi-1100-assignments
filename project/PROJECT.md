# Project status

The one place that says where the work is. Update it when a step is approved.

## Status

- **Assignment:** A4
- **Stage file:** [`harness/stages/A4-build-validate.md`](../harness/stages/A4-build-validate.md)
- **Current step:** 6 · All 4 comparisons done 2026-12-15. Mean ROC AUC on the 5 folds: run 0 (size-rule benchmark) 0.748, run 1 (logistic regression) 0.777, run 2 (no logs) 0.775, run 3 (CatBoost) 0.776, run 4 (CatBoost + floor area) 0.776 ([`A4/experiments/results.csv`](A4/experiments/results.csv)). The human chose run 1, logistic regression; settings frozen in [`A4/experiments/final.yaml`](A4/experiments/final.yaml)
- **Next:** step 7 · get "approved", then score the holdout once with `A4/score_holdout.py --open-holdout`. Practised on June only so far
- **Checklist:** [`A4/plan.md`](A4/plan.md)

| Assignment | State |
|---|---|
| A3 | Written and pushed ([`A3/plan.md`](A3/plan.md)). Recording and submission are the human's; not confirmed here yet |
| A4 | In progress: data pipeline done, experiments next |
| A5 | Not started (brief released; save it when A5 starts) |

## Settled in chat

Decisions the human made in chat that no other file owns yet.

- **Git author** (2026-12-14): Alexander King, `112135162+BROOKSGATE@users.noreply.github.com`, set for this repo only.
- **Commits** (2026-12-15): after each A4 experiment, two local commits without asking: the code and config first, then the results from a rerun on that commit. Ask before any other commit, and before every push.
- **GitHub repo** (2026-12-14; done 2026-12-15, https://github.com/BROOKSGATE/aidi-1100-assignments): when A3 is finished, create a public repo `aidi-1100-assignments` on the human's GitHub account with `gh repo create` and push, after asking. Then run walk test 2 on the committed harness. Data stays out (`.gitignore`).
- **`manage` skill on trial** (2026-12-15): keep it, and judge it again after the first hard task in A4. No more new skills before A3 is submitted.
- **Yes/no cut-off** (2026-12-15): the class is `1` when the probability is 0.5 or more, and the probability is always shown, so the analyst can still pick their own cut-off. Why: the classes are nearly even (54.1% `1`s, January–June) and neither mistake has a known higher cost. Now in `A3.md` Part 3.8.
- **A4 choices** (2026-12-15): the holdout run scores the chosen model and the benchmark (`harness/experiments.md`); feature code starts from the PLUTO record (decision 0005); 4 comparisons, and sales with one price on several lots are kept (`A4/A4.md` Part 1).

## Open questions

- When are A3 and A4 due? No file has the dates; the human checks the course site.
- Has A3 been recorded and submitted?

## Lessons

(Dated lines from the Learn stage.)

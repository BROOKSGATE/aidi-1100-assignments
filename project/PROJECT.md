# Project status

The one place that says where the work is. Update it when a step is approved.

## Status

- **Assignment:** A3
- **Stage file:** [`harness/stages/A3-understand-design.md`](../harness/stages/A3-understand-design.md)
- **Current step:** 1 · Part 1 harness: drafted, steered, walk test 1 done before the commit (fix applied). Local commit made 2026-12-14 (author: Alexander King, GitHub noreply email). Step 2 · Part 2 framing done (2026-12-14). Step 3 data check done. Step 4 · Part 3 decisions done (2026-12-14; records in `harness/decisions/` 0001–0003). Part 3 fixes committed (caf8f48, 2026-12-15). Step 5 · Part 4 features done (2026-12-15). Part 1 took / left out / steering / walk test written (2026-12-15). Final check done (2026-12-15; PLUTO columns in `A3/evidence/pluto_columns.md`). Pushed to https://github.com/BROOKSGATE/aidi-1100-assignments (public, 2026-12-15). Walk test 2 passed (2026-12-15; `A3/evidence/walk-test-2.md`). Experiment rules added (2026-12-15: `harness/experiments.md`, decision 0004) and A3 counts corrected to January–June rows. `manage` skill added (2026-12-15: task card before a change to more than one file). Overlap fix done (2026-12-15: logistic regression drops raw floor area, CatBoost keeps it; `A3/evidence/feature_overlap.md`). Walk test 3 passed (2026-12-15; `A3/evidence/walk-test-3.md`). Metrics rules added (2026-12-15: `A3.md` Part 3.8, decision 0004, `harness/experiments.md`). All of this is committed and pushed with the human's yes. Next: human reads `A3.md`, records (R.1) and submits the repo link
- **Checklist:** [`A3/plan.md`](A3/plan.md)

| Assignment | State |
|---|---|
| A3 | In progress |
| A4 | Not started (brief not released) |
| A5 | Not started (brief not released) |

## Settled in chat

Decisions the human made in chat that no other file owns yet.

- **Git author** (2026-12-14): Alexander King, `112135162+BROOKSGATE@users.noreply.github.com`, set for this repo only.
- **Commits** (2026-12-14): local commits only, one at the end of each part (harness, Part 2, Part 3, Part 4) as a backup. Ask before each commit. Nothing is pushed until A3 is finished.
- **GitHub repo** (2026-12-14; done 2026-12-15, https://github.com/BROOKSGATE/aidi-1100-assignments): when A3 is finished, create a public repo `aidi-1100-assignments` on the human's GitHub account with `gh repo create` and push, after asking. Then run walk test 2 on the committed harness. Data stays out (`.gitignore`).
- **`manage` skill on trial** (2026-12-15): keep it, and judge it again after the first hard task in A4. No more new skills before A3 is submitted.
- **Yes/no cut-off** (2026-12-15): the class is `1` when the probability is 0.5 or more, and the probability is always shown, so the analyst can still pick their own cut-off. Why: the classes are nearly even (54.1% `1`s, January–June) and neither mistake has a known higher cost. Now in `A3.md` Part 3.8.
- **Waiting for the A4 brief** (2026-12-15): add four points from the Nov 10 lecture to `harness/experiments.md` and the A4 stage: feature selection before tuning, an overlap limit (correlation 0.7, VIF 5 with ZIP columns), how much each fold's features differ, and named dataset versions.

## Open questions

- When is A3 due? No file has the date; the human checks the course site (found in walk test 3).

## Lessons

(Dated lines from the Learn stage.)

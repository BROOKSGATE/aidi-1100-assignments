# Project status

The one place that says where the work is. Update it when a step is approved.

## Status

- **Assignment:** A5
- **Stage file:** [`harness/stages/A5-release.md`](../harness/stages/A5-release.md)
- **Current step:** 7, final check and walk test done ([`A5/evidence/final_check.md`](A5/evidence/final_check.md)); the walk test's crash and doc findings fixed; 58 tests pass
- **Next:** the Learn stage for A5; then the optional app (a web page for `/predict`), on its own branch
- **Checklist:** the stage file's "Done when"

| Assignment | State |
|---|---|
| A3 | Submitted, confirmed by the human 2026-12-15 ([`A3/plan.md`](A3/plan.md)) |
| A4 | Submitted, confirmed by the human 2026-12-19 ([`A4/A4.md`](A4/A4.md)) |
| A5 | Submitted with its video, confirmed by the human 2026-12-20 ([`A5/A5.md`](A5/A5.md)) |

## Settled in chat

Decisions the human made in chat that no other file owns yet.

- **Git author** (2026-12-14): Alexander King, `112135162+BROOKSGATE@users.noreply.github.com`, set for this repo only.
- **Commits** (2026-12-15): after each A4 experiment, two local commits without asking: the code and config first, then the results from a rerun on that commit. Ask before any other commit, and before every push.
- **GitHub repo** (2026-12-14; done 2026-12-15, https://github.com/BROOKSGATE/aidi-1100-assignments): when A3 is finished, create a public repo `aidi-1100-assignments` on the human's GitHub account with `gh repo create` and push, after asking. Then run walk test 2 on the committed harness. Data stays out (`.gitignore`).
- **`manage` skill on trial** (2026-12-15): keep it, and judge it again after the first hard task in A4. No more new skills before A3 is submitted.
- **Yes/no cut-off** (2026-12-15): the class is `1` when the probability is 0.5 or more, and the probability is always shown, so the analyst can still pick their own cut-off. Why: the classes are nearly even (54.1% `1`s, January–June) and neither mistake has a known higher cost. Now in `A3.md` Part 3.8.
- **A5 choices** (2026-12-19): A2 app copied to `A5/app/main.py`, keeping `/add`; SQLite storage keyed on BBL; address lookup from PLUTO only; sale dates 2025-01-02 to 2026-01-01; model copied into the Docker image, imported data mounted; top 3 reasons from the model's coefficients; drift monitoring left out (not in the A5 brief). Recorded in `A5/A5.md` Part 1.
- **A4 choices** (2026-12-15): the holdout run scores the chosen model and the benchmark (`harness/experiments.md`); feature code starts from the PLUTO record (decision 0005); 4 comparisons, and sales with one price on several lots are kept (`A4/A4.md` Part 1).

## Open questions


## Lessons

(Dated lines from the Learn stage.)

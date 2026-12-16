# Project status

The one place that says where the work is. Update it when a step is approved.

## Status

- **Assignment:** A4
- **Stage file:** [`harness/stages/A4-build-validate.md`](../harness/stages/A4-build-validate.md)
- **Current step:** final check done ([`A4/evidence/final_check.md`](A4/evidence/final_check.md)). [`A4.md`](A4/A4.md) is written, and A4 is on GitHub. Logistic regression won and scored 0.794 on the holdout, size-rule benchmark 0.763 ([`A4/experiments/holdout.md`](A4/experiments/holdout.md)); no retuning, no switching model
- **Next:** the human records the video and submits A4. Then start A5
- **Checklist:** [`A4/plan.md`](A4/plan.md)

| Assignment | State |
|---|---|
| A3 | Submitted, confirmed by the human 2026-12-15 ([`A3/plan.md`](A3/plan.md)) |
| A4 | In progress: experiments, holdout and A5 hand-off and write-up done; recording and submission left |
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

- When is A4 due? No file has the date; the human checks the course site.

## Lessons

(Dated lines from the Learn stage.)

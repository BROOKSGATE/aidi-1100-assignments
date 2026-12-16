# A4 · Build + Validate

One job: write the spec, build the training data pipeline, then train, tune and
compare the models chosen in A3, and save what A5 needs.

## Inputs

- [A4 brief](../../project/A4/brief.md)
- [`project/A4/plan.md`](../../project/A4/plan.md): every requirement with its status; update it after each approved step
- [`project/A4/A4.md`](../../project/A4/A4.md) Part 1: the spec. Build only what it says
- [`project/A3/A3.md`](../../project/A3/A3.md) Parts 2–4 and `harness/decisions/`: build exactly what A3 decided
- [Glossary](../GLOSSARY.md)
- [Experiments](../experiments.md): how to run, record and compare every model run

**Do not load:** the A5 stage file; holdout rows until step 7, except for the reference counts and the split check (class share, PSI).

## Steps

Do one step, show the result, wait for "approved".

1. **Compare the A4 brief with A3's decisions.** List any conflict as a human
   call before writing code.
2. **Write the spec** (`A4.md` Part 1): intent, scope, exclusions, acceptance
   checks, changes from A3. No code before it is approved.
3. **Agree the code layout and test seams** (`tdd` skill). Test only two
   seams: the label (comparison window, ≥20 comparison sales) and the
   feature module (PLUTO record + sale date + past sales → features,
   [decision 0005](../decisions/0005-feature-code-starts-from-the-pluto-record.md)).
4. **Data pipeline, test-first.** One command: raw files → eligible sales →
   PLUTO join → label → features. Check it against the brief's reference
   counts. The data loader returns development rows only unless a flag opens
   the holdout.
5. **Experiments** on the development period, following
   [`experiments.md`](../experiments.md), one at a time: the benchmark, then
   the 4 comparisons in the spec. Each is tuned the same way. Then name the
   winner with [decision 0004](../decisions/0004-winner-rule-and-served-model.md).
6. **Freeze:** commit the final config, show the human the results table, and
   get "approved" to open the holdout.
7. **One holdout evaluation** of the chosen model and the benchmark, with the
   A3 primary metric. Log it in `project/A4/experiments/holdout.md`.
8. **Save the A5 hand-off:** trained model, metadata, one worked example.
9. **Write up** `A4.md` Part 4: results, comparisons, chosen model,
   explainability, splits, what changed from A3.

## When a result looks wrong

1. Reproduce it end to end.
2. Compare with a version that works (earlier commit, simpler model, training vs serving).
3. Change one thing at a time.
4. Look for evidence against your own explanation. A diagnosis is evidence, not permission to change code.

## Done when

- [ ] Every acceptance check in `A4.md` Part 1 passes
- [ ] One command rebuilds the table, and the brief's reference counts match
- [ ] Tests pass for the label and feature module
- [ ] Benchmark and every chosen model scored on the same folds, with all 5 fold scores shown
- [ ] Every experiment has a config, saved results and a row in `results.csv`, including the ones that didn't help
- [ ] The winning experiment, re-run from its config, gives the same numbers
- [ ] The "Checks before trusting a score" list in `experiments.md` passes for the winner
- [ ] Winner chosen with decision 0004, before the holdout was opened
- [ ] Holdout used once, after all choices were frozen, and logged
- [ ] 3 to 5 comparisons after the benchmark, each changing one thing, expectation written first
- [ ] Feature module imports on its own, from a PLUTO record, a sale date and past sales
- [ ] Saved model and metadata load, and reproduce the saved example
- [ ] `A4.md` Parts 1 and 4: jot notes only, ≤4 per point
- [ ] `project/A4/plan.md` and `PROJECT.md` updated
- [ ] Every unanswered question is in `project/PROJECT.md` › Open questions

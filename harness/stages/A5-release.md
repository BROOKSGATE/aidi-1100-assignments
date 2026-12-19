# A5 · Release (serve the model)

One job: serve the A4 model behind `/predict` in the Assignment 2 FastAPI app,
in Docker: an address and a proposed sale date in; class, probability and
trace metadata out. Brief: [`project/A5/brief.md`](../../project/A5/brief.md).

## Inputs

- A5 brief: [`project/A5/brief.md`](../../project/A5/brief.md)
- The A4 hand-off: `project/A4/model/` (model, metadata, worked example) and
  `project/A4/features.py`
- A3 feature list (`A3.md` Part 4) and A3 decisions on explainability
  (`A3.md` Part 3, area 9)
- The Assignment 2 app: https://github.com/BROOKSGATE/aidi-1100-assignment2
  (`main.py`, `/add`)

**Do not load:** A4 training code other than the feature builder and the saved model.

**Holdout sales in A5:** use them only as past **comparison sales**, dated
before the **proposed sale date**. Never use them to train, tune, choose
features or score the model again. Why: a request for 2025-09-15 needs the 12
months of sales before it, which includes July to September. Those sales had
already happened by that date, so this isn't **leakage**.

## Steps

Do one step, show the result, wait for "approved". Each step maps to a brief part.

1. **Set up:** save the brief, this checklist, `PROJECT.md` pointing at A5.
2. **Part 1 · spec** in `project/A5/A5.md`: intent, scope, exclusions,
   acceptance examples with exact responses, changes from A3.
3. **Part 2 · import (ETL)**, test-first: schema with a key, storage choice,
   data contract, rejects file with reasons, rerun without duplicates, one bad
   record shown.
4. **Part 3 · inference pipeline:** address → one / no / several lots →
   imported data → A4 `features.py` (no second version) → saved model.
5. **Part 4 · endpoint:** `/predict` in the A2 app, Pydantic request, clear
   errors, then a `Dockerfile` (copy or mount, with a reason).
6. **Part 5 · tests:** feature parity on the A4 example, endpoint good and
   problem requests, data contract.
7. **Final check** against the brief, a walk test, then push after asking.

## When a result looks wrong

1. Reproduce it end to end.
2. Compare with a version that works (earlier commit, simpler model, training vs serving).
3. Change one thing at a time.
4. Look for evidence against your own explanation. A diagnosis is evidence, not permission to change code.

## Done when

From the brief ("What you submit" and Parts 1–5):

- [ ] Public repo has the code, tests and `project/A5/A5.md` (jot notes, at most 4 per point)
- [ ] Part 1: intent, scope, exclusions, acceptance examples (one good request
      and address not found, ambiguous address, invalid date, each with its
      exact response), and changes from A3 with reasons
- [ ] Part 2: PLUTO (and sales, if needed) loaded with a defined schema and key;
      storage choice justified; rerun adds no duplicates; contract rejects go to
      a rejects file with a reason; a bad record shown; jot note on what happens
      when the data changes
- [ ] Part 3: supported address formats decided; lookup returns one, none or
      several lots; data read from the import, not the raw files; features from
      A4's `features.py`; prediction from the saved model and metadata
- [ ] Part 4: `/predict` in the A2 app; Pydantic request; response has
      probability, class, model version, PLUTO version and BBL; each problem
      request gets a sensible status and message without crashing;
      `docker build` and `docker run` serve `/predict`; copy-or-mount jot note
- [ ] Part 5: parity test passes (serving features equal the A4 example's
      features); endpoint tests pass; contract test passes (bad record rejected
      with a reason, rerun adds no rows)
- [ ] The served model is the one scored on the holdout, and its experiment
      name is recorded with it
- [ ] `PROJECT.md` updated, and every unanswered question in its Open questions
- [ ] The human's recording (8 minutes or less): import with a bad record,
      container started, `/predict` for a good and a problem address, tests run.
      Speaking notes stay on the Mac, never in Git

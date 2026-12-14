# A5 · Release (serve the model)

One job: serve the A4 model behind a FastAPI endpoint: an address and a date
in, class, probability and top reasons out. **Draft:** update this file when
the A5 brief is released.

## Inputs

- A5 brief (save it to `project/A5/brief.md` when released)
- The A4 model and its feature builder
- A3 decisions on drift and explainability (`A3.md` Part 3, area 9)

**Do not load:** the holdout rows; A4 training code other than the feature builder and the saved model.

## Steps

Do one step, show the result, wait for "approved".

1. **Compare the A5 brief with A3 and A4.** List conflicts as human calls.
2. **Agree the endpoint contract** (`tdd` seams): request and response match
   the A3 Part 2 example.
3. **Prediction-time pipeline:** address → PLUTO lot → features, using the
   same feature code as A4.
4. **Endpoint**, test-first, returning class, probability and reasons.
5. **Drift monitoring** as decided in A3 (e.g. PSI on incoming features, share
   of `1`s predicted).
6. **Run it locally** and show the A3 example request working.

## When a result looks wrong

1. Reproduce it end to end.
2. Compare with a version that works (earlier commit, simpler model, training vs serving).
3. Change one thing at a time.
4. Look for evidence against your own explanation. A diagnosis is evidence, not permission to change code.

## Done when

- [ ] The A3 example request returns a class, probability and reasons
- [ ] Training and serving use the same feature code
- [ ] Drift check runs and reports
- [ ] `PROJECT.md` updated
- [ ] Every unanswered question is in `project/PROJECT.md` › Open questions

(Add the A5 brief's own requirements here when it is released.)

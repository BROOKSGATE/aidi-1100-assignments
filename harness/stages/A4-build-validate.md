# A4 · Build + Validate

One job: build the training data pipeline, then train, tune and compare the
models chosen in A3. **Draft:** update this file when the A4 brief is released.

## Inputs

- A4 brief (save it to `project/A4/brief.md` when released)
- [`project/A3/A3.md`](../../project/A3/A3.md) Parts 2–4 and `harness/decisions/`: build exactly what A3 decided
- [Glossary](../GLOSSARY.md)

**Do not load:** the A5 stage file; holdout rows until step 5.

## Steps

Do one step, show the result, wait for "approved".

1. **Compare the A4 brief with A3's decisions.** List any conflict as a human
   call before writing code.
2. **Agree the code layout and test seams** (`tdd` skill). Test only two
   seams: the label (comparison window, ≥20 comparison sales) and the
   feature builder (address + date → features).
3. **Data pipeline, test-first.** Eligible sales → label → features. The
   feature builder takes an address and a date, so A5 can reuse it.
4. **Benchmark and models** on the development period with the A3
   cross-validation and tuning choices.
5. **One holdout evaluation**, with the A3 primary metric. Record that it was
   run, once.
6. **Write up** results as A4 asks.

## When a result looks wrong

1. Reproduce it end to end.
2. Compare with a version that works (earlier commit, simpler model, training vs serving).
3. Change one thing at a time.
4. Look for evidence against your own explanation. A diagnosis is evidence, not permission to change code.

## Done when

- [ ] Tests pass for the label and feature builder
- [ ] Benchmark and every chosen model scored with the same validation
- [ ] Holdout used once, after all choices were frozen
- [ ] Feature builder works from an address and a date only
- [ ] A4 write-up and `PROJECT.md` updated
- [ ] Every unanswered question is in `project/PROJECT.md` › Open questions

(Add the A4 brief's own requirements here when it is released.)

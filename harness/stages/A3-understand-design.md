# A3 · Understand + Design

One job: build the harness, frame the problem, make the 9 research decisions
and choose features. **No model code.** Code to check counts in the data is
allowed (put it in `project/A3/eda/`).

## Inputs

- [A3 brief](../../project/A3/brief.md)
- [`project/PROJECT.md`](../../project/PROJECT.md), [glossary](../GLOSSARY.md), `harness/decisions/`
- [`project/A3/plan.md`](../../project/A3/plan.md): every requirement with its status; update it after each approved step
- [`project/A3/recording-notes.md`](../../project/A3/recording-notes.md): add the plain sentence for each approved decision
- Data in `project/data/raw/`: 2024 and 2025 Queens sales workbooks, PLUTO 24v2
  (ask before downloading)

**Do not load:** the A4 or A5 stage files; holdout rows (Jul–Dec 2025), except to report their class share and how they differ from the development period.

## Steps

Do one step, show the result, wait for "approved".

1. **Part 1 · Harness.** Draft → human steers → commit → walk test (fresh
   session, no history, "what do I do for A3?") → fix one thing → commit.
   Record took / left out / steering / walk test in `A3.md` Part 1.
2. **Part 2 · Framing.** Run `/grill-with-docs`: the user and their decision;
   class, probability or both; one example request (a real PLUTO address and a
   2025 date) and its response; what one training row is; repeat sales of a lot.
3. **Data check.** Load the data and confirm the facts the decisions rest on:
   PLUTO 24v2 column names, eligible sale counts, skipped sales, share of `1`s
   in the development period and the holdout. Save tables or screenshots to
   `project/A3/evidence/`. Don't use holdout numbers to choose anything except
   to report the split difference.
4. **Part 3 · Decisions.** One area at a time, in the brief's order (models,
   preprocessing, class balance, outliers, validation, features, tuning,
   metrics, drift and explainability). For each: options and trade-offs, a
   pick, the data fact behind it, and one plain-English sentence the human
   could say in the recording → human decides (`/decision-ladder` if hard)
   → ≤4 jot notes in `A3.md`. Hard-to-reverse choices also go in
   `harness/decisions/`.
5. **Part 4 · Features.** At least 5 features: what, source column, how built
   from an address and a date. Plus one tempting sales-workbook column left
   out, and why it would make the model look better than it is.
6. **Final check.** Run the Done when list below; update `PROJECT.md`.

## Outputs

- Harness files, committed
- [`project/A3/A3.md`](../../project/A3/A3.md) Parts 1–4
- Updated glossary, `harness/decisions/`, `project/A3/evidence/`

## Done when

- [ ] Harness committed: entry file, a stage for A3, A4, A5, ≥1 skill used, glossary
- [ ] Walk test done, result and one fix recorded in `A3.md`
- [ ] Part 2: user, decision, class/probability, one example, row definition, repeat sales
- [ ] Part 3: all 9 areas have a choice and a why, consistent with the chosen models
- [ ] Part 4: ≥5 features, each buildable from an address and a date; one left-out column
- [ ] Evidence: PLUTO 24v2 columns exist; share of `1`s checked; counts in `evidence/`
- [ ] `A3.md` is jot notes only, ≤4 per decision, no padding
- [ ] `PROJECT.md` shows A3 complete
- [ ] Every unanswered question is in `project/PROJECT.md` › Open questions

## Human check

The human approves each step and every decision. The recording (≤10 min,
screen, voice and face) is the human's: harness and walk test first, then
decisions and features.

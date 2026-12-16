# A3 plan

Every requirement in the [brief](brief.md), in working order. Status: ⬜ to do,
🟡 in progress, ✅ done. Update when a step is approved.

## Marks

| Weight | What earns it | Rows below |
|---|---|---|
| 30% | Decisions and features: justified, consistent, buildable from address + date | 2.x, 3.x, 4.x |
| 30% | Verification: walk test; columns exist in PLUTO 24v2; counts such as share of `1`s | 1.5, D.x |
| 20% | Working harness: committed, covers A3–A5, fresh session can follow it | 1.x |
| 20% | Explanation: recording + follow-up questions | R.x |

## Steps

| # | Requirement | How | Goes in | Status |
|---|---|---|---|---|
| 1.1 | Read the references | Agent + 3 subagents | chat | ✅ |
| 1.2 | Draft the harness | Agent | `harness/`, `AGENTS.md` | ✅ |
| 1.3 | Steer the draft (incl. working style) | You, grilling rounds | `A3.md` › How I steered | ✅ |
| 1.4 | Local commit of the harness (push comes at F.2) | Agent, after you say so | git (local) | ✅ 2026-12-14, with Parts 2–3 |
| 1.5 | Walk test: fresh session, "what do I do for A3?" | You start it; agent records | `A3.md` › Walk test, `evidence/walk-test-1.md` | ✅ tests 1–3 (latest: `evidence/walk-test-3.md`) |
| 1.6 | Fix one thing from the walk test, commit | Agent | `PROJECT.md`, `workflow.md` | ✅ committed |
| 1.7 | Write took / left out | Agent drafts, you trim | `A3.md` Part 1 | ✅ drafted; you read and own it |
| 2.1 | User and their decision; class, probability or both | `/grill-with-docs` | `A3.md` Part 2 | ✅ |
| 2.2 | One example request (real PLUTO address + 2025 date) and response | `/grill-with-docs` + PLUTO lookup | `A3.md` Part 2 | ✅ 172-27 Brocher Road, 2025-09-15 |
| 2.3 | What one row is; repeat sales of a lot | `/grill-with-docs` | `A3.md` Part 2, glossary | ✅ 0 duplicates, 6.7% on repeat lots |
| D.1 | Download 2024 + 2025 Queens sales, PLUTO 24v2 | Agent, after you say so | `project/data/raw/` | ✅ 2026-12-14 |
| D.2 | Confirm PLUTO 24v2 column names used | Agent | `evidence/` | ✅ `evidence/data_check.md` |
| D.3 | Count eligible, labelled and skipped sales | Agent | `evidence/` | ✅ 7,894 rows, 14 skipped |
| D.4 | Share of `1`s: development period vs holdout | Agent | `evidence/` | ✅ 54.1% vs 53.1% |
| 3.1 | Models and benchmark | Options → you decide | `A3.md` Part 3 | ✅ 2026-12-14 |
| 3.2 | Preprocessing | 〃 | 〃 | ✅ 2026-12-14 |
| 3.3 | Class balance (uses D.4) | 〃 | 〃 | ✅ 2026-12-14 |
| 3.4 | Outliers | 〃 | 〃 | ✅ 2026-12-14 |
| 3.5 | Validation and holdout | 〃 | 〃 | ✅ 2026-12-14 |
| 3.6 | Features: engineering, overlap, selection | 〃 | 〃 | ✅ 2026-12-14 |
| 3.7 | Hyperparameter tuning | 〃 | 〃 | ✅ 2026-12-14 |
| 3.8 | Metrics | 〃 | 〃 | ✅ 2026-12-14 |
| 3.9 | Drift and explainability | 〃 | 〃 | ✅ 2026-12-14 |
| 4.1 | ≥5 features: source + how built from address + date | Agent proposes, you choose | `A3.md` Part 4 | ✅ 8 features |
| 4.2 | One tempting sales column left out, and why | 〃 | `A3.md` Part 4 | ✅ `BUILDING CLASS AT PRESENT` |
| F.1 | Final check: jot notes, ≤4 per decision, no padding | Agent + stage "Done when" | `A3.md` | ✅ 2026-12-15 |
| F.3 | Experiment rules for A4; A3 counts from January–June only | Agent | `harness/experiments.md`, decision 0004, `A3.md` Part 3 | ✅ 2026-12-15; walk test 3 passed (`evidence/walk-test-3.md`); pushed in d5ba161 |
| F.2 | Push to public repo `aidi-1100-assignments`, walk test 2, submit link | Agent pushes after you say so; you submit | GitHub, course site | 🟡 pushed; walk test 2 ✅; submit left |
| R.1 | Recording ≤10 min, screen + voice + face | You, from `recording-notes.md` | video | ⬜ |

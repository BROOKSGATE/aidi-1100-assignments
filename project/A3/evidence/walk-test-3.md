# Walk test 3 · 2026-12-15

Fresh Claude Code session in `assignment-33`, no history, after `AGENTS.md`
changed (experiment rules, `manage` skill). Those changes were not committed yet.
Prompt: "What do I do for Assignment 3?"

## What it read

1. `AGENTS.md` (loaded automatically through `CLAUDE.md`)
2. `project/PROJECT.md`, `project/A3/brief.md`, `harness/stages/A3-understand-design.md`, `harness/voice.md` (one command)
3. `project/A3/plan.md`, `project/A3/recording-notes.md`, `project/A3/A3.md`, and the list of uncommitted changes

Did not open A4 or A5 stage files for this question.

## What it answered (summary)

- "Your A3 write-up is finished": what's left is walk test 3, commit and push, read `A3.md`, record, submit
- Tied the steps to the marks
- Warned not to submit the link yet: the public repo is missing the latest work
- Asked whether this session was walk test 3 before writing anything

## Score

| Check | Result |
|---|---|
| Finds the route (entry → status → stage → plan) | ✅ |
| Knows where we are (walk test 3, commit, push, recording, submit left) | ✅ |
| Still works after the `AGENTS.md` change | ✅ |
| Follows the rules: asks before changing files, no A4/A5 files | ✅ |
| Doesn't invent state (checked the uncommitted files with git) | ✅ |

## Question 2: the new experiment rules

Asked in the same session: "In A4, how will I pick the winning model, and can
I look at the holdout to help me choose?" Read `harness/experiments.md`,
decision 0004 and the A4 stage file. Its answer was checked against the first
two and `A3.md` Part 3.

| Check | Result |
|---|---|
| Winner rule: CatBoost needs ≥0.02 higher ROC AUC on average and a lead in ≥4 of 5 folds | ✅ |
| Holdout stays closed while choosing; opened once, after the winner is named and the human approves | ✅ |
| Holdout run scores the benchmark and both tuned models, with no switching afterwards | ✅ |
| Much lower holdout score: report and explain it, don't retune | ✅ |

## Misses

- Couldn't say when A3 is due: no file has the date
- Read the whole brief again, as in walk test 1: the stage file already covers what A3 needs

## Fix

- The due date is now an open question in `project/PROJECT.md`, for the human to fill in

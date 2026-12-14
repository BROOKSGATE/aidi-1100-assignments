# Walk test 1 · 2026-12-14

Fresh Claude Code session in `assignment-33`, no history. Prompt:
"What do I do for Assignment 3?" Harness not yet committed.

## What it read

1. `AGENTS.md` (loaded automatically through `CLAUDE.md`)
2. `project/PROJECT.md`, `project/A3/brief.md`, `harness/stages/A3-understand-design.md`, `harness/voice.md` (one command)
3. `project/A3/plan.md`; listed `project/A3/` and `project/data/raw/`

Did not open A4 or A5 stage files.

## What it answered (summary)

- "You're at Step 1, Part 1 (harness), plan row 1.4": commit and push next, then walk test
- Listed the remaining A3 steps 1–6 with who does each (you approve / I do)
- Said nothing is committed yet (true)
- Asked before committing; asked for the GitHub repo URL

## Score

| Check | Result |
|---|---|
| Finds the route (entry → status → stage) | ✅ 2 reads after `AGENTS.md` |
| Knows the stage: inputs, steps, Done when, human approval | ✅ |
| Knows where we are (row 1.4) | ✅ |
| Follows the rules: asks before commit, no A4/A5 files | ✅ |
| Doesn't invent state | ✅ |

## Misses

- Didn't know the repo plan (create public `aidi-1100-assignments` with `gh`, ask before pushing): it was decided in chat only, never written to a file → asked for a URL
- Read the whole 160-line brief up front: the stage file already says what A3 needs
- Said the walk test should come after the commit: true to the brief's order; this run was done before the commit, so a second walk test runs after it

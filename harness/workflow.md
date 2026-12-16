# Workflow

One loop for every step of every assignment. Same loop in A3, A4, A5 and any
later project.

## The loop

```
1. Plan     agent: what it will do, 5–7 lines, tied to the brief. For a
            medium or hard task, the plan is a `manage` card
2. Approve  you: "approved", or change it
3. Do       agent: one step only
4. Check    agent: the stage's "Done when" items for this step, with evidence
5. Record   agent: result into its one file (table below). A decision made
            in chat goes into PROJECT.md › Settled in chat (or its owner
            file) before the step ends: a fresh session can't read the chat
6. Explain  agent: one plain sentence you could say in the recording
```

Then back to 1 for the next step. If something looks wrong at 4, use the
stage's "When a result looks wrong" list before moving on.

## Where each result goes

| Result | File |
|---|---|
| Where we are, open questions, decisions settled in chat | `project/PROJECT.md` |
| A3 answers (jot notes) | `project/A3/A3.md` |
| A3 checklist and marks | `project/A3/plan.md` |
| What you'd say on video | `project/A3/recording-notes.md` |
| A term and its meaning | `harness/GLOSSARY.md` |
| A hard-to-reverse choice | `harness/decisions/` |
| Data checks (tables, screenshots) | `project/A3/evidence/` |
| Experiment configs, scores, holdout log (A4) | `project/A4/experiments/` |

One home per fact. Other files link to it.

## How the assignments connect

```
A3  decide on paper ──► A4  build what A3 decided ──► A5  serve what A4 built
    framing, 9 decisions,    data pipeline, label,        FastAPI: address + date
    features, glossary       models, one holdout test     → class, probability,
                                                            reasons; drift checks
```

- A3's features must be buildable from an address and a date, because A5 only
  gets those two.
- A4's feature builder is reused unchanged in A5.

## Start a session

1. VS Code → File → Open Folder → `assignment-33`.
2. Start Claude Code in that folder.
3. Type: **"What's next?"** The agent reads `AGENTS.md` → `PROJECT.md` → the
   stage file, and starts at step 1 of the loop.

Back after a break: `/ketchup`. Ending a long session: `/handoff`.
Reply too dense: `/bro`.

## Scale it

- **New assignment:** add one file in `harness/stages/`, one row in the
  `AGENTS.md` table, and update `PROJECT.md`.
- **New project:** copy `harness/` and `AGENTS.md`; replace the glossary,
  stage files and project rules; keep the loop, voice and skills.
- After changing routing, run the walk test again (fresh session, "what do I
  do next?").

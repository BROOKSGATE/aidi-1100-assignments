---
name: manage
description: "Size a task and agree its limits before changing files: goal, what may change, what must not, when it's done, when to stop. Use for /manage, before any change to more than one file, before any change to the label, features, folds, metric or holdout, and when a fix has failed or a result looks wrong."
---

# Manage

Agree the limits before the work, so the human steers it instead of finding
out afterwards. Follow the [voice](../../voice.md).

## 1. Size the task

| Size | When | Do |
|---|---|---|
| Small | One file, easy to undo, clear fix | No card. Do it and say what changed |
| Medium | More than one file, clear fix | Card, then "approved" |
| Hard | Cause or approach unknown, or too big for one card | Investigation card first: no project files change. Then split the work into medium cards |

- A change to the label, features, folds, metric or holdout is never small.
- Not sure between two sizes? Pick the bigger one and say why.
- If the task turns out bigger than its size, stop and resize it.

## 2. Write the card

In chat, one line each. It is this step's plan in the [workflow](../../workflow.md) loop, not an extra one.

```text
Size:             medium, because …
Goal:             one outcome, in plain words
May change:       each file by name
Must not change:  what is most at risk here
Done when:        a check that can fail, with the evidence to show
Stop if:          what would make this the wrong approach
```

Wait for "approved". It covers this card only.

## 3. Work inside it

1. Re-read the goal. Open only the files the card needs, and only the section needed from long ones.
2. Make one change, run the check, show the result, wait. If the card has several changes, say which one is next.
3. Compare `git status` with the state before the card. A changed file that isn't on the card gets reported, not explained away.
4. A problem outside the goal gets one line in the reply. Don't fix it.

## 4. Stop and ask

Stop, show the current state and use [human-call](../human-call/SKILL.md) when:

- the work needs a file that isn't on the card
- three rounds of fix-and-recheck have left things no better
- the only way to pass is to weaken a test, a check, the metric or the goal
- the evidence says the goal itself is wrong

Don't undo or rewrite earlier work to get unstuck without asking.

## 5. Keep the chat short

- One hard task per session.
- Suggest `/handoff` and a fresh session when a hard task ends, when the same mistake happens twice, or when the human says the context panel is past about half. The agent can't reliably see how full it is.

Adapted from the ICM workspace template (MIT): stop after three rounds
(`workflows/03_build`), stay on the goal and don't weaken checks
(`safeguards.md`), load only what's needed. The sizes and the card are this
repo's own. Three rounds and half full are starting points: adjust from use.

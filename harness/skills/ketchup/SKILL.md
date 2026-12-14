---
name: ketchup
description: "Catch the user up on this chat since their last message: where we are, how we got here and why, and what's next, leading with every call waiting on them. Use for /ketchup."
disable-model-invocation: true
---

# Ketchup

Catch the user up on this chat since the last message they wrote before
`/ketchup`. Assume they remember their last message and nothing after it.

Keep this turn read-only: change no files. Follow the [voice](../../voice.md).
Say what changed for the user, not how you did it. Leave out commands and file
paths unless the user needs one to act.

## Gather

- Your own work since their last message.
- `## Open questions` in [`project/PROJECT.md`](../../../project/PROJECT.md):
  each one waiting on the user is a call.
- The current stage's "Done when" list: which items are now true.

A call is something only the user can decide: a project choice, an approval,
a download or install, a commit. Work you can do yourself is not a call. Never
invent one to fill the reply.

## Reply with three headings

### Where we are

One or two sentences: the current assignment and stage, and how many calls
wait on the user.

### How we got here, and why

Under 100 words. One bullet per thing the user asked for: what came of it,
why, and whether it is done, failed or not checked.

### What's next

- **Needs you:** each call in about 30 words: the call, your pick, and what it
  changes. A call that needs more follows [human-call](../human-call/SKILL.md).
  If none, write "Nothing needs you."
- **Next for me:** one line, or "Nothing."

Adapted from the ICM workspace template's `ketchup` (MIT): pull-request and
multi-agent parts removed for a solo course repo.

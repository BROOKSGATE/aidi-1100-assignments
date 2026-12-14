---
name: handoff
description: "Leave a pointer note so a fresh session can pick up the work. The note says where each fact lives, not what it says. Use for /handoff."
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Hand the work to a fresh session with a pointer note: it says where to look,
not what is there. Why: a summary goes stale, and the next session believes it.

1. **File each fact in its owner first.**
   - Where we are and open questions → [`project/PROJECT.md`](../../../project/PROJECT.md).
   - A term → [`harness/GLOSSARY.md`](../../GLOSSARY.md).
   - A hard-to-reverse decision → `harness/decisions/`.
   - An A3 answer → `project/A3/A3.md`.
   A fact with no owner is a question for the human, not a line in the note.
2. **Check each fact against the files and `git status`** before pointing to
   it. A note written from memory carries stale facts forward.
3. **Write pointers only.** Each line names a file and heading, or a command.
   One exception: the human's words that the next step depends on and that
   live only in this chat. Quote each in one sentence with its date.

   ```text
   Where we are:    project/PROJECT.md › Status (A3, Part 3, decision 4)
   How we got here: harness/decisions/, project/A3/A3.md › Part 3
   Next:            harness/stages/A3-understand-design.md › step 4
   Skills:          /decision-ladder
   Human's words:   "Keep year built 0 as missing, not drop" (2026-12-14)
   Before relying:  check each pointer against the files and git status
   ```

4. **Add what went wrong,** if anything: each miss the next session could
   repeat, in one line, with why and where its fix lives.
5. **Save the note** to `project/HANDOFF.md` (overwrite the old one) and give
   its path. Leave out keys, passwords and personal details.

If the human passed arguments, they say what the next session is for: point
"Next" there.

Adapted from the ICM workspace template's `handoff` (MIT), which builds on
mattpocock/skills `handoff` (MIT): pull-request and advisor parts removed for
a solo course repo.

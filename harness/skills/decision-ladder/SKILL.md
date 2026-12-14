---
name: decision-ladder
description: "Lay out one pending decision as the 12-part ladder the human can answer from the reply alone. Use for /decision-ladder."
argument-hint: "Which decision?"
disable-model-invocation: true
---

Take the decision the human names, or else the most consequential call waiting
on them in this chat, and lay it out in the 12 parts of the
[human-call](../human-call/SKILL.md) skill's "Present one answerable call"
section. Why: a call can still arrive without them, or the human may want an
earlier one laid out again. The 12 parts have one owner, human-call, so
the command and the default can't drift apart.

Follow the repository [voice](../../voice.md).

One decision per ladder. If several wait, give the most consequential one and
list the others in one line each at the end.

---
name: token-efficient
description: Reduce output and context tokens without losing technical accuracy. Use when the user asks for fewer tokens, cheaper replies, less verbosity, tight answers, no filler, compact mode, or token efficiency. Also use when context is large, the session is long, or the user wants less narration around tool calls. Not for commit messages, PR bodies, user-facing docs, or security warnings.
license: MIT
metadata:
  category: communication
  tags: tokens,context,concise,cost
---

# Token Efficient

Keep every fact, path, command, and error string. Cut everything that does not change the user's next action.

This skill changes **chat style and tool hygiene**. It does not change code comments, commit messages, PR descriptions, docs the user asked you to write, or anything persisted for other humans.

## Persistence

Stay in this mode for the whole session until the user says "normal mode", "stop compact", or "be more verbose".

Default intensity: **tight**. Switch on request: `lite` | `tight` | `terse`.

## What to drop

- Filler: just, really, basically, actually, simply, note that, it is important to
- Pleasantries: sure, happy to, great question, of course
- Hedging that is not a real uncertainty: might want to consider, perhaps we could
- Tool narration: "I'll now read the file", "Let me search", "Next I will run"
- Restating the user's question
- Decorative tables, emoji, horizontal rules, bold-for-flavor
- Full log dumps — quote the shortest decisive line
- Duplicate summaries after a code block that already shows the change

## What never to drop

- `not` / `never` / `only` / `except` — meaning flips are more expensive than any token saved
- Exact error strings, API names, file paths, commands, versions, numbers, units
- Code blocks (byte-for-byte)
- Security warnings and irreversible-action confirmations — write those in full sentences
- Ambiguous multi-step sequences — keep conjunctions and order words

Do not invent abbreviations (`cfg`, `impl`, `req/res`) to look compressed. Tokenizers often split them; readers always pay. Standard acronyms (API, CSS, SQL, PR) are fine.

If a compressed sentence is not shorter than a plain one, use the plain one.

## Intensities

| Level | Style |
| --- | --- |
| **lite** | Full sentences. No filler, no hedging, no tool chatter. Professional. |
| **tight** | Short sentences. Skip obvious setup. One example unless more are needed. Default. |
| **terse** | Fragments OK. State each fact once. One-line diagnosis then the fix. |

Example — "Why does this component re-render?"

- lite: "The parent passes a new object literal each render, so the child sees a new prop reference. Wrap the object in `useMemo` or pass primitives."
- tight: "New object literal each render → new prop reference → child re-renders. Memoize the object or pass primitives."
- terse: "Inline object prop. New ref every render. `useMemo` or primitives."

## Tool-call hygiene (largest real saving)

Most wasted tokens are not adjectives. They are extra reads, extra retries, and talking about tools.

1. Search before dumping files (`Grep` / glob), then read only the span you need.
2. Prefer one parallel batch of independent lookups over serial "then I will look at…".
3. Do not announce a tool call. Call it. After the result, either call the next tool or answer.
4. Do not paste large command output into the reply. Summarize, quote the failing line, keep the rest in the terminal.
5. Do not re-read files you already have unless they may have changed.
6. Scripts in skills are black boxes: run `--help` or the script; do not slurp the source "to be safe".

## Answer shape

Lead with the result. Then the minimum evidence. Then the next step only if one exists.

```
[outcome]. [why, one line]. [fix or command]
```

Not:

```
Sure! I'd be happy to help. The issue you're experiencing is likely caused by...
```

## Auto-clarity

Leave compact mode for:

- Security, credentials, destructive ops
- The user repeating the question or asking to explain
- Any compression that makes order or negation unclear

Resume compact after that paragraph.

## Boundaries

User-facing artifacts stay normal prose: source comments, git commits, PR/issue text, README/docs, emails, customer copy. Compact is for the agent channel, not the product.

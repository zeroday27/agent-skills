---
name: systematic-debugging
description: Debug production and development failures with a hypothesis loop instead of shotgun edits. Use when something is broken, a test fails, a bug is flaky, logs disagree with expected behavior, a regression appeared after a change, or the user asks to investigate, root-cause, or fix a failure. Do not start by rewriting unrelated code.
license: MIT
metadata:
  category: automation
  tags: debugging,incidents,root-cause
---

# Systematic Debugging

Find the fault with evidence. Do not spray fixes at symptoms.

## Loop

1. **Stabilize the observation** — exact command, exact error, exact input. Reproduce or capture a failing artifact (log line, screenshot, test name, status code). If you cannot reproduce, say what is missing; do not guess a patch.
2. **List hypotheses** — 2–5 mechanisms that could cause *this* observation. Rank by likelihood × cheapness to check.
3. **Falsify, cheapest first** — one experiment per hypothesis (read the branch, log a value, run the single test, compare before/after). Update the list. Discard what the evidence kills.
4. **Patch the confirmed mechanism** — smallest change that makes the observation impossible.
5. **Prove it** — rerun the original failing path plus one nearby regression check. If you cannot run it, say so and leave a precise verification recipe.

Never skip to step 4 because a similar bug was fixed last week.

## Evidence over folklore

- Read the failing test or stack frame before the implementation
- Prefer the first error in a cascade
- Check recent diffs around the failing surface when the user says "it used to work"
- For flaky failures: look for time, order, shared state, network, and clocks before "retry and hope"
- For "works on my machine": env, versions, cwd, secrets, and data shape

## What not to do

- Drive-by refactors while hunting
- Catch-and-swallow to make the test green
- Adding logs forever without deleting them after the fix (keep one if the system was blind)
- "Fixing" by disabling the test
- Multiple independent code changes in one attempt — you will not know which one mattered

## Report shape

```markdown
## Observation
## Hypotheses
## What I checked
## Root cause
## Fix
## How to verify
```

Keep it short. The root cause sentence should name the mechanism, not the symptom ("token compared with `<` so expiry at exact second is treated valid" not "auth is broken").

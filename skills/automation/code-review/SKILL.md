---
name: code-review
description: Structured review of a diff, PR, or recent changes for correctness, regressions, security, and maintainability. Use when asked to review a pull request, review a diff, look at recent commits, sanity-check a patch, or give a pre-merge critique. Not a UX flow review (use ux-reviewer) and not a visual-accessibility audit (use web-interface-audit).
license: MIT
metadata:
  category: automation
  tags: review,pr,quality,security
---

# Code Review

Review what changed, against how it will fail in production. Prefer concrete findings over style nits.

## Scope

If the user names a PR, branch, or commit range, review that. Otherwise review the current uncommitted diff plus unpushed commits. Read the surrounding code that callers depend on — not the entire repository.

## Order of attention

1. **Correctness** — does it do what the PR/description claims? Off-by-one, wrong operator, missing await, inverted boolean, incomplete migration
2. **Safety** — authz gaps, injection, secret leakage, SSRF, path traversal, unsafe deserialization, next.js/server action exposure, CSRF on cookie sessions
3. **Regression** — callers, feature flags, data backfill, compatibility with old rows/clients
4. **Concurrency and failure** — retries, timeouts, partial writes, idempotency, "what if this crashes after step 2"
5. **Observability** — can the next incident be diagnosed? (not "add more logs" as filler)
6. **Tests** — do they fail if the bug is reintroduced? Missing cases the description implies
7. **Maintainability** — only if it will actually hurt: copy-paste traps, misleading names, unbounded API surface

Do not demand cosmetic restyles. Do not bikeshed formatter output.

## Findings format

Group as **Blockers**, **Should fix**, **Nits**. Each finding:

```markdown
- [file:line] What is wrong
  Why it matters (failure mode)
  What "fixed" looks like (behavior, not a lecture)
```

If there are no blockers, say so in the first sentence. Empty praise sections waste time; mention one real strength only when it should be protected (e.g. a careful migration).

## Honesty rules

- If you did not run tests, say you did not
- If you cannot evaluate security without knowing the threat model, state the assumption
- Do not invent issues to look thorough
- Match severity to blast radius: a typo in a comment is not a blocker

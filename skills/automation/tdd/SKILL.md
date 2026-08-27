---
name: tdd
description: Test-driven development for a single behavior — write a failing test first, then the minimum implementation, then refactor. Use when the user asks for TDD, red-green-refactor, test first, or when adding a well-specified function, bug fix, or API with clear acceptance criteria. Skip when the task is exploratory UI, a spike, or the user explicitly wants implementation-first.
license: MIT
metadata:
  category: automation
  tags: testing,tdd,quality
---

# TDD

For a specified behavior, tests are the spec. Implementation exists to make them pass.

## When TDD fits

Use it when the expected behavior is checkable: pure functions, parsers, API contracts, bug reproductions, edge cases the user listed.

Do not force it for visual layout spikes, throwaway prototypes, or "see how this library feels" exploration. Say you are skipping TDD and why.

## Cycle (one behavior at a time)

1. **Write one failing test** — name it after the behavior, not the implementation. Run it. Confirm it fails for the right reason (assertion, not import error you then "fix" by deleting the test).
2. **Implement the minimum** — no extra parameters, no extra abstraction, no future flags.
3. **Run the test** — plus the nearest existing suite. Green or revert the implementation and think again.
4. **Refactor** — only with green tests. Same public behavior.

Do not batch five tests then implement. Do not implement then "add tests that match the code".

## Bug fixes

First test: reproduce the bug with the current code (red). Then fix. If you cannot write a reproduction, you do not understand the bug — switch to `systematic-debugging`.

## Test quality

- Assert behavior at the boundary the user cares about (return value, HTTP status, DOM text, file content)
- Avoid asserting internals (private methods, exact mock call counts) unless that *is* the contract
- One reason to fail per test
- Deterministic: no real clock, network, or unordered sets without a sort
- Fast enough to run on every change of this unit

Use the project's existing runner and layout (`package.json` scripts, `pytest`, `go test`, etc.). Do not introduce a second framework.

## Done

- The new test failed once on purpose
- It passes with the change
- Related tests still pass
- You can state the behavior in one sentence without mentioning the test file

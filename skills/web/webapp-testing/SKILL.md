---
name: webapp-testing
description: Verify a running web app in a real browser — click, type, submit, screenshot, and check console errors. Use when asked to test the UI, exercise a flow, confirm a frontend change, capture what the user sees, debug client-only behavior, or run Playwright/browser checks. Prefer this over screenshots-only when behavior can break.
license: MIT
metadata:
  category: web
  tags: testing,playwright,browser,e2e
---

# Web App Testing

Code review cannot see a disabled button, a hydration mismatch, or a click that hits the overlay. Drive the UI.

## Default stack

Use **Playwright** (Python `sync_playwright` or the project's existing runner). If the repo already has Playwright/Cypress/Vitest browser tests, extend those instead of adding a parallel stack.

Chromium, headless, unless the user needs a headed debug session.

## Decision tree

```
Is a dedicated e2e suite already in the repo?
  yes → add or run a test there (match naming and helpers)
  no  → write a short script or one-off Playwright file
Is the server already running?
  yes → hit that origin
  no  → start it the way the repo documents, wait for ready, then test
```

Do not assume `localhost:3000`. Read `package.json`, `compose`, README, or `.cursor/environment.json` for the real command and port.

## Reconnaissance then action

For dynamic apps:

1. `goto` the URL
2. Wait until the UI is actually there (`networkidle` is a heuristic; prefer a role/text locator for the thing you came to test)
3. Screenshot or dump locators if the selector is unknown
4. Act with role/text locators (`get_by_role`, `get_by_label`) — not brittle CSS hashes
5. Assert something the user would notice (heading, error text, URL, table row), not just `status === 200`

Never inspect the DOM before the client has rendered.

## What to exercise (when the user changed UI)

- The happy path they asked for, end to end
- The empty and error states if those templates changed
- Keyboard: Tab to the control, Activate
- A second viewport if layout changed (e.g. 375px and 1280px)
- Console errors and failed network calls after the flow

A single screenshot of a quiet page is not a test.

## Hygiene

- Close the browser
- Do not commit secrets into test fixtures
- Prefer `data-testid` only when roles/labels cannot be stable
- Keep one-off scripts out of the product bundle; put durable tests next to the existing suite
- If you start a server, do not leak it: know how it was launched and how to stop it

## Report

```markdown
## Flow
## Result (pass/fail)
## Evidence (assertion, screenshot path, console errors)
## Not verified
```

"Not verified" is required when browser tools were missing, the server would not start, or auth blocked the path.

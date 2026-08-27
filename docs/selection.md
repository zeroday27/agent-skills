# Why these skills

This catalog is a **curated subset**, not a mirror of every popular GitHub skill. Sources consulted: [agentskills.io](https://agentskills.io) (spec + authoring best practices), [Cursor skills docs](https://cursor.com/docs/skills), Anthropic's public skill examples, Vercel Labs' agent-skills (web-design-guidelines, react-best-practices), and widely installed token-saving skills such as Caveman.

## UI / UX

| Need | Skill here | Why not just clone the viral one |
| --- | --- | --- |
| Structural product critique | `ux-reviewer` (already in repo) | Flow-level, not component nits |
| New visual UI | `frontend-design` | Same job as Anthropic's frontend-design example: distinctive identity, avoid the default AI look — written original, MIT |
| Implementation audit | `web-interface-audit` | Same job as Vercel web-interface-guidelines (a11y, focus, forms, motion) without a required network fetch of a remote `command.md` |
| Copy | `ux-writing` | Errors/empty states/CTAs fail in real apps even when CSS is fine |
| Proof it works | `webapp-testing` | Screenshot-only "verification" misses broken submits |

## Token reduction

Two different costs:

1. **Always-on context** — giant rules and long skill descriptions. Fix with progressive disclosure (`skill-authoring`).
2. **Per-reply output and tool chatter** — filler, log dumps, "I'll now read the file". Fix with `token-efficient`.

Caveman-style article-dropping and fake abbreviations often do not save tokens under real tokenizers and they mangle security warnings. This repo's compact skill keeps code, errors, and irreversible warnings exact, and treats **tool hygiene** (grep before full-file reads, scripts as black boxes) as the larger saving.

## Real-world engineering

`systematic-debugging`, `tdd`, `code-review`, and `tabular-data` cover the loop teams actually pay for: fail, prove, patch, review, and keep bulk data out of the prompt.

Not bundled (on purpose): Anthropic document skills (docx/pdf/pptx/xlsx) are source-available with separate license terms; vendor deploy skills (claimable Vercel deploys) are account-specific; React-only performance encyclopedias are better installed from [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) when the repo is a Next.js app.
